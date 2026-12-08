"""Moteur 0.2.3 — heure 5 min expiree et partiellement traitee. Aucun reseau, aucun state/ vivant."""
import copy
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine"))
import run  # noqa: E402
from tests.test_engine import FakeMarket, H  # noqa: E402

MIN5 = 300
# Instant fixe, aligne sur l'heure : "maintenant" = D0 + 100 h.
D0 = 1_800_000_000 // H * H
NOW = D0 + 100 * H + 12 * 60        # 12 min apres le debut d'une heure
ETH, XBT = "ETHUSDC", "XBTUSDC"
META = {"base": "ETH", "altname": ETH, "key": ETH, "pair_decimals": 2, "lot_decimals": 8,
        "ordermin": .002, "costmin": .5}


def bars(start, end, low=1500.0, high=1520.0, close=1510.0):
    return [(t, 1510.0, high, low, close) for t in range(start, end, MIN5)]


def hourly(start, end, low=1500.0, high=1520.0):
    return [(t, 1510.0, high, low, 1510.0) for t in range(start, end, H)]


def eth_state(active_from, price=1418.0, last_candle=None, last_m5=None, cash=1000.0):
    st = run.new_state(D0)
    st["pairs"][ETH] = dict(META)
    st["cash"] = cash
    st["open_orders"].append({
        "id": "O0108", "pair": ETH, "side": "buy", "qty": .28, "price": price,
        "stop_loss": price - 100, "take_profit": None, "created": "x",
        "active_from": active_from, "parent": None, "decision_id": "d",
        "compartment": "medium"})
    if last_candle is not None:
        st["last_candle"][ETH] = last_candle
    if last_m5 is not None:
        st["last_m5"][ETH] = last_m5
    return st


def recent_market(start, pair=ETH, **kw):
    """5 min recentes (dans la retention) + 1 h complete, depuis `start`."""
    end = (NOW // MIN5) * MIN5
    return FakeMarket(candles={pair: hourly(start - H, NOW // H * H, **kw)},
                      candles5={pair: bars(start, end, **kw)})


def eth_errors(errors):
    """Le benchmark BTC est toujours rejoue ; ces tests ne regardent que ETH."""
    return [e for e in errors if ETH in e]


class ExpiredPartialHourTests(unittest.TestCase):
    # Reproduction du 08/12 : curseurs ETH figes, heure partiellement traitee
    # ancienne de > 60 h, nouvel ordre posÃ© bien apres.
    def stale_eth(self, active_from=NOW - 10 * H):
        stale_hour = NOW - 90 * H
        stale_hour -= stale_hour % H
        return eth_state(active_from, last_candle=stale_hour - H, last_m5=stale_hour + MIN5), stale_hour

    def test_stale_cursor_without_active_order_does_not_block_new_order(self):
        af = NOW - 10 * H
        af -= af % H - MIN5 * 3
        st, stale_hour = self.stale_eth(af)
        market = recent_market(af - af % H)          # prix toujours > 1418
        events, fills, errors = run.replay_candles(st, market, NOW)
        self.assertEqual(eth_errors(errors), [])
        self.assertFalse(fills)
        self.assertTrue(any(e["type"] == "execution_gap_skipped" and e["pair"] == ETH
                            and e["reason"] == "no_active_order" for e in events))
        self.assertFalse(any(e["type"] in ("execution_fallback", "execution_gap") for e in events))
        # Le curseur avance maintenant jusqu'a la derniere bougie fermee.
        self.assertGreater(st["last_candle"][ETH], stale_hour)
        self.assertGreater(st["last_m5"][ETH], af)
        # Pas de fill instantane, l'ordre reste en attente.
        self.assertEqual([o["id"] for o in st["open_orders"]], ["O0108"])

    def test_no_fill_from_hours_before_order_was_active(self):
        # L'heure sautee contient un creux a 1400 (< 1418) : sans ordre actif,
        # il ne doit produire aucun fill.
        af = NOW - 10 * H
        af -= af % H - MIN5 * 3
        st, stale_hour = self.stale_eth(af)
        market = recent_market(af - af % H)
        market.candles[ETH] += hourly(stale_hour, stale_hour + H, low=1400.0)
        market.candles5[ETH] += bars(stale_hour, stale_hour + H, low=1400.0)
        _, fills, _ = run.replay_candles(st, market, NOW)
        self.assertFalse(fills)
        self.assertEqual(len(st["open_orders"]), 1)

    def test_order_still_fills_from_its_activation_if_price_touches(self):
        af = NOW - 10 * H
        af -= af % H - MIN5 * 3
        st, _ = self.stale_eth(af)
        market = recent_market(af - af % H)
        touch = af + 2 * H
        market.candles5[ETH] = [b if b[0] != touch else (b[0], 1430, 1430, 1410.0, 1425)
                                for b in market.candles5[ETH]]
        market.candles[ETH] = [c if c[0] != touch - touch % H else (c[0], 1510, 1520, 1410.0, 1510)
                               for c in market.candles[ETH]]
        _, fills, _ = run.replay_candles(st, market, NOW)
        self.assertEqual(len(fills), 1)
        self.assertEqual(fills[0]["price"], 1418.0)
        self.assertEqual(fills[0]["ts"], touch)

    def test_order_not_filled_before_its_5min_activation(self):
        # Un creux AVANT active_from, dans la meme heure, ne remplit pas l'ordre.
        af = NOW - 5 * H
        af -= af % H - MIN5 * 3                      # hh:15
        st, _ = self.stale_eth(af)
        market = recent_market(af - af % H)
        hour = af - af % H
        market.candles5[ETH] = [b if b[0] != hour else (b[0], 1430, 1430, 1400.0, 1425)
                                for b in market.candles5[ETH]]
        _, fills, _ = run.replay_candles(st, market, NOW)
        self.assertFalse(fills)

    def test_active_order_in_expired_partial_hour_skips_with_warning_and_no_fill(self):
        stale_hour = (NOW - 90 * H) // H * H
        # Ordre actif depuis avant l'heure expiree, curseur au milieu de l'heure.
        st = eth_state(stale_hour - 5 * H, last_candle=stale_hour - H,
                       last_m5=stale_hour + MIN5)
        # Seule l'heure expiree partiellement traitee a un creux sous la limite
        # (1 h : 1400). Les autres heures expirees (repli 1 h autorise, ADR-35) ne touchent pas.
        market = recent_market(NOW // H * H - 40 * H)
        market.candles[ETH] = (hourly(stale_hour - H, stale_hour, low=1500.0)
                               + hourly(stale_hour, stale_hour + H, low=1400.0)
                               + hourly(stale_hour + H, NOW // H * H - 40 * H, low=1500.0)
                               + market.candles[ETH])
        events, fills, errors = run.replay_candles(st, market, NOW)
        self.assertFalse(fills)
        # Jamais de repli 1 h sur l'heure partiellement traitee elle-meme.
        self.assertFalse(any(e["type"] == "execution_fallback" and e["candle_ts"] == stale_hour
                             for e in events))
        gap = [e for e in events if e["type"] == "execution_gap"]
        self.assertEqual(len(gap), 1)
        self.assertTrue(gap[0]["needs_review"])
        self.assertFalse(gap[0]["fills_invented"])
        self.assertEqual(gap[0]["active_order_ids"], ["O0108"])
        self.assertEqual(gap[0]["lost_from_ts"], stale_hour + 2 * MIN5)
        self.assertEqual(gap[0]["lost_to_ts"], stale_hour + H)
        self.assertTrue(any("expire" in e and "O0108" in e for e in errors))
        self.assertEqual(len(st["open_orders"]), 1)

    def test_recent_partial_hour_still_waits(self):
        # Pas expire : on attend (les 5 min peuvent encore arriver).
        hour = (NOW - 3 * H) // H * H
        st = eth_state(hour - H, last_candle=hour - H, last_m5=hour + MIN5)
        market = FakeMarket(candles={ETH: hourly(hour - H, NOW // H * H)},
                            candles5={ETH: bars(hour + 10 * MIN5, (NOW // MIN5) * MIN5)})
        events, fills, errors = run.replay_candles(st, market, NOW)
        self.assertFalse(any(e["type"] in ("execution_gap", "execution_gap_skipped") for e in events))
        self.assertEqual(st["last_m5"][ETH], hour + MIN5)
        self.assertTrue(any("partiellement traite" in e or "incomplet" in e for e in errors))

    def test_gap_is_logged_once_then_idempotent(self):
        af = NOW - 10 * H
        af -= af % H - MIN5 * 3
        st, _ = self.stale_eth(af)
        market = recent_market(af - af % H)
        run.replay_candles(st, market, NOW)
        snap = copy.deepcopy(st)
        events, fills, errors = run.replay_candles(st, market, NOW)
        self.assertEqual(st, snap)
        self.assertEqual(([e for e in events if e.get('pair') == ETH], fills, eth_errors(errors)), ([], [], []))

    def test_other_pair_cursors_unchanged(self):
        af = NOW - 10 * H
        af -= af % H - MIN5 * 3
        st, _ = self.stale_eth(af)
        st["pairs"][XBT] = dict(META, base="BTC", altname=XBT, key=XBT)
        last = (NOW // H) * H - 3 * H
        st["last_candle"][XBT] = last - H
        st["last_m5"][XBT] = last + H - MIN5
        market = recent_market(af - af % H)
        market.candles[XBT] = hourly(last - H, NOW // H * H)
        market.candles5[XBT] = bars(last, (NOW // MIN5) * MIN5)
        solo = copy.deepcopy(st)
        solo["open_orders"] = []
        solo["last_candle"].pop(ETH), solo["last_m5"].pop(ETH)
        run.replay_candles(st, market, NOW)
        run.replay_candles(solo, market, NOW)
        for key in ("last_candle", "last_m5"):
            self.assertEqual(st[key][XBT], solo[key][XBT])

    def test_position_without_orders_with_stale_cursor_is_not_blocked(self):
        stale_hour = (NOW - 90 * H) // H * H
        st = run.new_state(D0)
        st["pairs"][ETH] = dict(META)
        st["positions"][ETH] = {"base": "ETH", "qty": .1, "avg_cost": 1400.0, "fees_paid": 0.0}
        st["last_candle"][ETH] = stale_hour - H
        st["last_m5"][ETH] = stale_hour + MIN5
        events, _, errors = run.replay_candles(st, recent_market(NOW // H * H - 5 * H), NOW)
        self.assertEqual(eth_errors(errors), [])
        self.assertTrue(any(e["type"] == "execution_gap_skipped" for e in events))


if __name__ == "__main__":
    unittest.main()
