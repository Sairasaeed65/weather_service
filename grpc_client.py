import grpc
import weather_pb2
import weather_pb2_grpc

channel = grpc.insecure_channel("localhost:50051")
stub = weather_pb2_grpc.WeatherServiceStub(channel)

request = weather_pb2.WeatherRequest(
    temperatures=[20, 22, 25, 30, 28]
)

response = stub.CalculateWeather(request)

print("Average:", response.average)
print("Minimum:", response.minimum)
print("Maximum:", response.maximum)
