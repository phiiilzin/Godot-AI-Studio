# Studio Benchmark project

This folder describes the benchmark that the orchestrator should create in a disposable Godot project. It intentionally does not ship an untested game project or prebuilt binary.

Use the specification in [docs/BENCHMARK.md](../../docs/BENCHMARK.md). Store generated benchmark projects outside the production game repository or under a clearly isolated temporary workspace. Keep a report with the engine build, renderer, device, commit, test commands, screenshots and performance measurements.

Do not mark the Studio ready merely because files were generated. The benchmark must import, run, be exercised and pass an independent audit.
