import inspect
import os
import time
from datetime import datetime
from utils.StoreToMySQL import store_transaction_result

def appium_transaction(name, test_name=None):
    """Measure and log an Appium transaction to MySQL."""
    if test_name is None:
        caller_frame = inspect.stack()[1]
        test_name = os.path.basename(caller_frame.filename)

    class TransactionContext:

        def __enter__(self):
            print(f"\nStarting transaction: {name} (Test: {test_name})")
            self.start_time = time.time()
            return self

        def __exit__(self, exc_type, exc_val, exc_tb):
            duration = round(time.time() - self.start_time, 2)
            status = "PASS" if exc_type is None else "FAIL"

            print(
                f"Ending transaction: {name} | "
                f"Status: {status} | Duration: {duration}s"
            )

            try:
                store_transaction_result(
                    test_name=test_name,
                    transaction=name,
                    status=status,
                    duration=duration,
                    timestamp=datetime.now(),
                )
            except Exception as e:
                print(f"Could not store transaction result: {e}")

            return False

    # IMPORTANT: This must be inside appium_transaction()
    return TransactionContext()
