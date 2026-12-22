#!/usr/bin/python
# -*- coding: utf-8 -*-

import os
import unittest

import weby_pilot


class BaseTest(unittest.TestCase):

    def test_basic(self):
        self.assertEqual(1 + 1, 2)

    def test_build_options(self):
        headless = os.environ.pop("HEADLESS", None)
        try:
            options = weby_pilot.WebyAPI.build_options()
            self.assertEqual(options.headless, False)

            for value in ("1", "true", "True"):
                os.environ["HEADLESS"] = value
                options = weby_pilot.WebyAPI.build_options()
                self.assertEqual(options.headless, True)

            for value in ("", "0", "false", "yes"):
                os.environ["HEADLESS"] = value
                options = weby_pilot.WebyAPI.build_options()
                self.assertEqual(options.headless, False)
        finally:
            os.environ.pop("HEADLESS", None)
            if headless is not None:
                os.environ["HEADLESS"] = headless
