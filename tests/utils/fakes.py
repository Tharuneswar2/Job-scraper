"""Simple fake objects used to unit test scraper helpers without Selenium."""

from __future__ import annotations


class FakeElement:
    def __init__(self, text: str = ""):
        self.text = text


class FakeWait:
    def __init__(self, text: str = ""):
        self._text = text

    def until(self, _condition):
        return FakeElement(self._text)


class FailingWait:
    def until(self, _condition):
        raise TimeoutError("Element did not load in time")


class ScriptTrackingDriver:
    def __init__(self):
        self.scripts = []

    def execute_script(self, script):
        self.scripts.append(script)

