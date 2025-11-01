import grpc
import inference_pb2
import inference_pb2_grpc
import argparse

def run(video_path):
    with grpc.insecure_channel('31.97.111.10:50051') as channel:
        stub = inference_pb2_grpc.InferenceStub(channel)
        
        def video_chunk_generator(video_path):
            with open(video_path, 'rb') as f:
                while True:
                    chunk = f.read(1024 * 1024) # Read 1MB at a time
                    if not chunk:
                        break
                    yield inference_pb2.VideoFrame(chunk=chunk)

        print(f"Sending video '{video_path}' for prediction...")
        response = stub.Predict(video_chunk_generator(video_path))
        
        print("\n" + "="*40)
        print("           INFERENCE RESULT")
        print("="*40)
        print(f"  Predicted Sign:    {response.predicted_sign}")
        print(f"  Confidence:        {response.confidence:.2%}")
        print("="*40 + "\n")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="gRPC client for sign language inference.")
    parser.add_argument("video_path", type=str, help="Path to the video file to be sent.")
    args = parser.parse_args()
    run(args.video_path)