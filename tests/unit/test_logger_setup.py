import logging

from logger import setup_logger


def test_setup_logger_returns_named_logger():
    logger = setup_logger()
    assert logger.name == "job_scraper"
    assert logger.level == logging.INFO


def test_setup_logger_does_not_duplicate_handlers():
    logger = setup_logger()
    initial_count = len(logger.handlers)
    setup_logger()
    assert len(logger.handlers) == initial_count
