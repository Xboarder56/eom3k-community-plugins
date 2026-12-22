# Brainfuck

Maus-Tec JSON Plugin stress-test. Runs a brainfuck interpreter each time a mode is set (`mode_set`) using a hardcoded
program that computes 42 (`++++++++[>+++++<-]>++.`) and logs the result.

Why do we need brainfuck? Because why not.

Exercises the full loop, branch, and byte-array path in mt-actions. The `log` output
will show integer `42` followed by `brainfuck: done` if everything worked correctly. The device's
log is on its USB serial port.

Abso-brain-fucking-lutely NOT intended for production use.

It is written for the plugin format of firmware 2.1. Version 1.0.0 was not: it only gave errors.

## License

MIT — see [LICENSE](../../LICENSE)
