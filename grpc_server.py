import grpc
from concurrent import futures
import weather_pb2
import weather_pb2_grpc

class WeatherService(weather_pb2_grpc.WeatherServiceServicer):
    def CalculateWeather(self, request, context):
        temps = request.temperatures
        
        avg = sum(temps) / len(temps)
        return weather_pb2.WeatherResponse(
            average=avg,
            minimum=min(temps),
            maximum=max(temps)
        )

server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
weather_pb2_grpc.add_WeatherServiceServicer_to_server(
    WeatherService(), server
)

server.add_insecure_port("[::]:50051")
server.start()
server.wait_for_termination()
