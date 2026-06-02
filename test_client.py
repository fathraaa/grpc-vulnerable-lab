import grpc
import sys
import auth_pb2
import auth_pb2_grpc

def run(username, password):
    # Establish a connection with the server
    channel = grpc.insecure_channel('localhost:50051')
    
    # Create a stub (client)
    stub = auth_pb2_grpc.AuthServiceStub(channel)
    
    # Create a request
    request = auth_pb2.LoginRequest(username=username, password=password)
    
    try:
        # Make the call
        response = stub.Login(request)
        print(f"Success: {response.success}")
        print(f"Message: {response.message}")
    except grpc.RpcError as e:
        print(f"RPC failed: {e.code()}, {e.details()}")

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python test_client.py <username> <password>")
        sys.exit(1)
        
    run(sys.argv[1], sys.argv[2])
