# MIGRATION: {"stage":"DONE","attempts":1,"tier":0,"model":"openai/gpt-oss-120b"}
# -*- coding: utf-8 -*-
"""
Test parsing of simple date and times using the Russian locale
"""

import sys
import time
import datetime
import pytest
import parsedatetime as pdt
from parsedatetime.context import pdtContext
from . import utils


def assert_expected_result(result, check, **kwargs):
    assert utils.compareResultByTimeTuplesAndFlags(result, check, **kwargs)


class TestRussianLocale:
    def setup_method(self):
        locale = "ru_RU"
        self.ptc = pdt.Constants(locale, usePyICU=False)
        self.cal = pdt.Calendar(self.ptc)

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

        if self.ptc.localeID != locale:
            pytest.skip("Locale not set to %s - check if PyICU is installed" % locale)

    def testTimes(self):
        start = datetime.datetime(
            self.yr, self.mth, self.dy, self.hr, self.mn, self.sec
        ).timetuple()
        target = datetime.datetime(self.yr, self.mth, self.dy, 23, 0, 0).timetuple()

        assert_expected_result(
            self.cal.parse("23:00:00", start),
            (
                target,
                pdtContext(
                    pdtContext.ACU_HOUR | pdtContext.ACU_MIN | pdtContext.ACU_SEC
                ),
            ),
        )
        assert_expected_result(
            self.cal.parse("23:00", start),
            (target, pdtContext(pdtContext.ACU_HOUR | pdtContext.ACU_MIN)),
        )
        assert_expected_result(
            self.cal.parse("2300", start),
            (target, pdtContext(pdtContext.ACU_HOUR | pdtContext.ACU_MIN)),
        )

        target = datetime.datetime(self.yr, self.mth, self.dy, 11, 0, 0).timetuple()

        assert_expected_result(
            self.cal.parse("11:00:00", start),
            (
                target,
                pdtContext(
                    pdtContext.ACU_HOUR | pdtContext.ACU_MIN | pdtContext.ACU_SEC
                ),
            ),
        )
        assert_expected_result(
            self.cal.parse("11:00", start),
            (target, pdtContext(pdtContext.ACU_HOUR | pdtContext.ACU_MIN)),
        )
        assert_expected_result(
            self.cal.parse("1100", start),
            (target, pdtContext(pdtContext.ACU_HOUR | pdtContext.ACU_MIN)),
        )

        target = datetime.datetime(self.yr, self.mth, self.dy, 7, 30, 0).timetuple()

        assert_expected_result(
            self.cal.parse("730", start),
            (target, pdtContext(pdtContext.ACU_HOUR | pdtContext.ACU_MIN)),
        )
        assert_expected_result(
            self.cal.parse("0730", start),
            (target, pdtContext(pdtContext.ACU_HOUR | pdtContext.ACU_MIN)),
        )

        target = datetime.datetime(self.yr, self.mth, self.dy, 17, 30, 0).timetuple()

        assert_expected_result(
            self.cal.parse("1730", start),
            (target, pdtContext(pdtContext.ACU_HOUR | pdtContext.ACU_MIN)),
        )
        assert_expected_result(
            self.cal.parse("173000", start),
            (
                target,
                pdtContext(
                    pdtContext.ACU_HOUR | pdtContext.ACU_MIN | pdtContext.ACU_SEC
                ),
            ),
        )

    def testDates(self):
        start = datetime.datetime(
            self.yr, self.mth, self.dy, self.hr, self.mn, self.sec
        ).timetuple()
        target = datetime.datetime(2006, 8, 25, self.hr, self.mn, self.sec).timetuple()

        assert_expected_result(
            self.cal.parse("25.08.2006", start),
            (
                target,
                pdtContext(
                    pdtContext.ACU_YEAR | pdtContext.ACU_MONTH | pdtContext.ACU_DAY
                ),
            ),
        )
        assert_expected_result(
            self.cal.parse("25.8.06", start),
            (
                target,
                pdtContext(
                    pdtContext.ACU_YEAR | pdtContext.ACU_MONTH | pdtContext.ACU_DAY
                ),
            ),
        )

        if self.mth > 8 or (self.mth == 8 and self.dy > 25):
            target = datetime.datetime(
                self.yr + 1, 8, 25, self.hr, self.mn, self.sec
            ).timetuple()
        else:
            target = datetime.datetime(
                self.yr, 8, 25, self.hr, self.mn, self.sec
            ).timetuple()

        assert_expected_result(
            self.cal.parse("25.8", start),
            (target, pdtContext(pdtContext.ACU_MONTH | pdtContext.ACU_DAY)),
        )
        assert_expected_result(
            self.cal.parse("25.08", start),
            (target, pdtContext(pdtContext.ACU_MONTH | pdtContext.ACU_DAY)),
        )

    def testDatesLang(self):
        if sys.version_info >= (3, 0):
            target = datetime.datetime(2006, 8, 25, 23, 5).timetuple()
            assert_expected_result(
                self.cal.parse("25 августа 2006 23:05"),
                (
                    target,
                    pdtContext(
                        pdtContext.ACU_YEAR
                        | pdtContext.ACU_MONTH
                        | pdtContext.ACU_DAY
                        | pdtContext.ACU_HOUR
                        | pdtContext.ACU_MIN
                    ),
                ),
            )
            target = datetime.datetime(
                2006, 8, 25, self.hr, self.mn, self.sec
            ).timetuple()
            assert_expected_result(
                self.cal.parse("25 августа 2006"),
                (
                    target,
                    pdtContext(
                        pdtContext.ACU_YEAR | pdtContext.ACU_MONTH | pdtContext.ACU_DAY
                    ),
                ),
            )

    def testConjugate(self):
        if sys.version_info >= (3, 0):
            target = datetime.datetime(2006, 9, 25, 23, 5).timetuple()
            assert_expected_result(
                self.cal.parse("25 сентября 2006 23:05"),
                (
                    target,
                    pdtContext(
                        pdtContext.ACU_YEAR
                        | pdtContext.ACU_MONTH
                        | pdtContext.ACU_DAY
                        | pdtContext.ACU_HOUR
                        | pdtContext.ACU_MIN
                    ),
                ),
            )
            # self.assertExpectedResult(
            #     self.cal.parse('25 сентябрь 2006 23:05'), (target, pdtContext(pdtContext.ACU_YEAR | pdtContext.ACU_MONTH | pdtContext.ACU_DAY | pdtContext.ACU_HOUR | pdtContext.ACU_MIN)))

    def testdayOffsets(self):
        def get_datetime(tuple_time):
            return datetime.datetime(*tuple_time[:6]).date()

        now = datetime.datetime.today().date()

        assert get_datetime(self.cal.parse("вчера")[0]) == now - datetime.timedelta(
            days=1
        )
        assert get_datetime(self.cal.parse("завтра")[0]) == now + datetime.timedelta(
            days=1
        )

        assert get_datetime(self.cal.parse("позавчера")[0]) == now - datetime.timedelta(
            days=2
        )

        assert get_datetime(
            self.cal.parse("послезавтра")[0]
        ) == now + datetime.timedelta(days=2)
