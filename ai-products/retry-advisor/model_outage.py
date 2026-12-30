"""Retry model that also knows whether the issuer looked down when the payment failed.

Rows need an "outage" flag, from outage.flag_outages. The flag is computed from
earlier attempts only, so the model never sees the future.
"""
import math

from model import RetryModel, _features


class RetryModelOutage(RetryModel):
    @staticmethod
    def features(row, delay):
        f = _features(row, delay)
        f["cls_delay_out"] = f"{row['failure_class']}|{delay}|{int(row['outage'])}"
        return f
