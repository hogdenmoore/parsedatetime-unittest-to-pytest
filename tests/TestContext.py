# MIGRATION: {"stage":"DONE","attempts":1,"tier":0,"model":"openai/gpt-oss-120b"}
# -*- coding: utf-8 -*-
"""
Test pdtContext
"""

import time
import parsedatetime as pdt
from parsedatetime.context import pdtContext


class test:
    def setup_method(self):
        self.cal = pdt.Calendar(version=pdt.VERSION_CONTEXT_STYLE)
        (
            self.yr,
            self.mth,
            self.dy,
            self.hr,
            self.mn,
            self.sec,
            self.wd,
            self.yd,
            self.isdst,
        ) = time.localtime()

    def testContext(self):
        assert self.cal.parse("5 min from now")[1] == pdtContext(
            pdtContext.ACU_MIN | pdtContext.ACU_NOW
        )
        assert self.cal.parse("5 min from now", version=pdt.VERSION_FLAG_STYLE)[1] == 2
        assert self.cal.parse("7/11/2015")[1] == pdtContext(
            pdtContext.ACU_YEAR | pdtContext.ACU_MONTH | pdtContext.ACU_DAY
        )
        assert self.cal.parse("7/11/2015", version=pdt.VERSION_FLAG_STYLE)[1] == 1
        assert self.cal.parse("14/32/2015")[1] == pdtContext(0)
        assert self.cal.parse("25:23")[1] == pdtContext()

    def testSources(self):
        assert self.cal.parse("afternoon 5pm")[1] == pdtContext(
            pdtContext.ACU_HALFDAY | pdtContext.ACU_HOUR
        )
        assert self.cal.parse("morning")[1] == pdtContext(pdtContext.ACU_HALFDAY)
        assert self.cal.parse("night", version=1)[1] == 2

    def testThreadRun(self):
        from threading import Thread

        t = Thread(target=lambda: self.cal.evalRanges("4p-6p"))
        t.start()
        t.join()
