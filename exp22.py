import unittest
import logging
from io import StringIO

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

loader = unittest.TestLoader()
suite = loader.discover(start_dir="tests")

stream = StringIO()
runner = unittest.TextTestRunner(stream=stream, verbosity=2)
result = runner.run(suite)

total = result.testsRun
failures = len(result.failures)
errors = len(result.errors)
passed = total - failures - errors

logging.info("===== BUILD REPORT =====")
logging.info(f"Total Tests: {total}")
logging.info(f"Passed: {passed}")
logging.info(f"Failures: {failures}")
logging.info(f"Errors: {errors}")

if failures == 0 and errors == 0:
    logging.info("BUILD STATUS: SUCCESS")
else:
    logging.error("BUILD STATUS: FAILED")

logging.info("===== TEST LOGS =====")
logging.info("\n" + stream.getvalue())