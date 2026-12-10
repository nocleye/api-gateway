import time
from concurrent import futures

import grpc

import echo_pb2
import echo_pb2_grpc


class Echo(echo_pb2_grpc.EchoServicer):
    def Say(self, request, context):
        return echo_pb2.SayReply(text="echo: " + request.text)

    def Count(self, request, context):
        for i in range(1, request.n + 1):
            if not context.is_active():  # the caller or the gateway ended the call
                return
            yield echo_pb2.CountReply(i=i)
            time.sleep(request.every_ms / 1000)


server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
echo_pb2_grpc.add_EchoServicer_to_server(Echo(), server)
server.add_insecure_port("0.0.0.0:50051")  # plaintext HTTP/2 (h2c)
server.start()
server.wait_for_termination()
