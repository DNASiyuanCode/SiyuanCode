import time

class Timer:
    """
    Timer class to report the elapsed time.
    """

    def __init__(self, msg = ""):
        self.start_time = None
        self.msg = msg

    def __enter__(self):
        self.start_time = time.perf_counter()
        return self

    def __exit__(self, *exc_info):
        elapsed = time.perf_counter() - self.start_time
        self.start_time = None
        print("%s Time: %f s" % (self.msg, elapsed))
