# Network access test results — 2026-12-08

| Source | Destination | Expected | Actual | Detail |
|---|---|---|---|---|
| host | gateway:8088→app | Allow | Allow | freight-booking-api-ok  |
| tester-app | app:8080 | Allow | Allow | freight-booking-api-ok |
| monitoring | app:8080 | Allow | Allow | freight-booking-api-ok |
| tester-app | db:5432 | Allow | Allow | tcp reachable (curl exit 52) |
| monitoring | db:5432 | Deny | Deny | curl exit 28 |
| tester-external | db:5432 | Deny | Deny | curl exit 28 |
| host | lab-db published port | Deny | Deny | No host port mapping for cs-lab-db |
| tester-app | DNS app | Allow | Allow | resolved |

Lab compose file: `network-lab/docker-compose.yml`. Data network is `internal: true`; database has no host port publish.
