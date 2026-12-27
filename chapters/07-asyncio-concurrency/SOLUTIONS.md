# Solution Notes

Create independent coroutine tasks through gather/TaskGroup, then await combined completion. Do not block the event loop with CPU work or synchronous network libraries.
