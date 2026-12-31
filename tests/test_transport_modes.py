
from app.services.transport_service import TransportService

service = TransportService()

result = service.plan_transport(
    origin="Chennai, Tamil Nadu",
    destination="Bengaluru, Karnataka",
    mode="train",
    travellers=4
)

for key, value in result.items():
    print(f"{key}: {value}")
