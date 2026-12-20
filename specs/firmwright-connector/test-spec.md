# CONN-FIRMWRIGHT-CONNECTOR — Test specification

| Test ID | Requirement | Proving test |
|---|---|---|
| T-001 | `CONN-FIRMWRIGHT-CONNECTOR-R001` | `tests/test_api_client.py::test_each_operation_calls_its_endpoint` |
| T-002 | `CONN-FIRMWRIGHT-CONNECTOR-R002` | `tests/test_api_client.py::test_an_empty_argument_refuses_before_the_run` |
| T-003 | `CONN-FIRMWRIGHT-CONNECTOR-R002` | `tests/test_api_client.py::test_every_contract_step_declares_its_refusals` |
| T-004 | `CONN-FIRMWRIGHT-CONNECTOR-R003` | `tests/test_ontology.py::test_the_join_properties_exist_with_core_ranges` |

SDK-generated behavior tests (fleet name, content, ontology, source, startup,
version) run from the SDK pytest plugin in any environment that installs it;
this repository copies none of them.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-FIRMWRIGHT-CONNECTOR-R001` | CONN-FIRMWRIGHT-CONNECTOR-R002 (an empty argument refuses before any run) | CONN-FIRMWRIGHT-CONNECTOR-R002 (a missing executable refuses with CLI_NOT_FOUND) | n/a: the tool holds no state | n/a: one run returns one result | n/a: each run is independent and the sandbox is cleaned | n/a: the `FIRMWRIGHT_TIMEOUT` setting bounds every run and an expired run is killed | n/a: the run holds no credential and the sandbox owns the files | n/a: the sandbox holds the run artifacts and the run cleans it |
| `CONN-FIRMWRIGHT-CONNECTOR-R002` | CONN-FIRMWRIGHT-CONNECTOR-R002 (the argument guard refuses the empty argument and the parse refuses a stdout that is no JSON) | CONN-FIRMWRIGHT-CONNECTOR-R002 (CLI_NOT_FOUND refuses the missing executable) | n/a: the tool holds no state | n/a: a refusal returns its code and the sandbox is cleaned | n/a: each run is independent and the sandbox is cleaned | CONN-FIRMWRIGHT-CONNECTOR-R002 (an expired run is killed with TIMEOUT) | n/a: the run holds no credential | n/a: the codes are the connector's own |
| `CONN-FIRMWRIGHT-CONNECTOR-R003` | n/a: the ontology file takes no input | CONN-FIRMWRIGHT-CONNECTOR-R001 (the join properties name this connector's record classes) | n/a: the ontology file is static data | n/a: the ontology file loads whole | n/a: no I/O beyond a file read | n/a: the test reads one file | n/a: the ontology holds no credential or data | CONN-FIRMWRIGHT-CONNECTOR-R003 (a missing join property or a non-core range fails the test) |
