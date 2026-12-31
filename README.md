# CP2K regtest h2o_linrtbse_scf.inp: rarely wrong energy

Data for the pull request that adds `GMIX_P T` to `h2o_linrtbse_scf.inp`, `h2o_linrtbse_tda.inp` and `h2o_linrtbse_abba.inp` in `tests/QS/regtest-rtbse-linearized`. The last two start from the wavefunction of the first.

H₂O with GAPW, PBE0 and Pulay mixing. Release build of the CP2K master of 30 December 2026 (commit 3943705; the later commits up to 7633801 do not change this test), GCC 14.3, two MPI processes with two OpenMP threads each. The same input was run 100 times with and 100 times without `GMIX_P T`.

![SCF convergence](convergence.png)

- `inputs/`: `h2o_linrtbse_scf_current_master.inp` (without `GMIX_P T`), and the three inputs of the pull request (with it).
- `runs_current_master.txt`, `runs_this_pull_request.txt`: number of the run, exit code, total energy (Ha), SCF steps, run time (ms) of all runs.
- `run_times_current_master.txt`, `run_times_this_pull_request.txt`: ten runs of the three tests one after the other, for the comparison of the run times: test, number of the run, exit code, run time (ms), SCF steps.
- `outputs_current_master/`, `outputs_this_pull_request/`: outputs of the runs 1 to 10, shown in the figure (`plot.py`).
