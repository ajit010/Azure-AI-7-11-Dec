## Call Health Tool Example
## Demonstrates how to call a custom health check tool and retrieve application health status.

from health_tools import get_application_health

print(get_application_health("inventory-api"))