from collections.abc import Callable

def tests(*fn: Callable[[], bool | None]):
    test = len(fn)
    success: int = 0
    failed: int = 0
    for test in fn:
        try:
            test()
        except Exception as e:
            print(f"Test failed: {e}")
            failed += 1
        else:
            success += 1

    print("TEST FINISHED")
    print(f"Success: {success}")
    print(f"Failed:  {failed}")