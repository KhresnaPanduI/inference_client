---



\# gRPC Sign Language Inference Client



This repository contains a Python client designed to communicate with a remote gRPC server for sign language recognition. The client streams a video file (`.mp4`) to the server and prints the resulting prediction and confidence score.



\## Prerequisites



Before you begin, ensure you have the following installed on your system:



\*   \*\*Python\*\* (version 3.8 or newer)

\*   \*\*Git\*\*



\## Setup and Installation



Follow these steps to set up the project environment on your local machine.



\#### 1. Clone the Repository



First, clone this repository to your local machine using Git.



```bash

git clone https://github.com/KhresnaPanduI/inference\_client.git

cd inference\_client

```



\#### 2. Install `uv` (A Fast Python Package Manager)



This project uses `uv` to manage its virtual environment and dependencies. Open your terminal (PowerShell, Command Prompt, or Bash) and run the appropriate command for your operating system.



\*   \*\*On Windows (in PowerShell):\*\*

&nbsp;   ```powershell

&nbsp;   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

&nbsp;   ```



\*   \*\*On macOS and Linux:\*\*

&nbsp;   ```bash

&nbsp;   curl -LsSf https://astral.sh/uv/install.sh | sh

&nbsp;   ```

&nbsp;   \*Note: You may need to restart your terminal after installation for the `uv` command to be recognized.\*



\#### 3. Create and Activate a Virtual Environment



Once `uv` is installed, create a virtual environment within the project directory.



```bash

uv venv

```



Next, activate the environment. This isolates the project's dependencies from your global Python installation.



\*   \*\*On Windows (in PowerShell):\*\*

&nbsp;   ```powershell

&nbsp;   .venv\\Scripts\\activate

&nbsp;   ```



\*   \*\*On macOS and Linux:\*\*

&nbsp;   ```bash

&nbsp;   source .venv/bin/activate

&nbsp;   ```



You will know the environment is active when you see `(.venv)` at the beginning of your terminal prompt.



\#### 4. Install Required Libraries



With the virtual environment active, install the necessary gRPC libraries using `uv`.



```bash

uv pip install grpcio grpcio-tools

```



\## Running the Client



To get a prediction, run the `client.py` script and provide the path to a video file as a command-line argument.



Sample video files are included in the `data/` directory.



\#### Example Usage:



```bash

python client.py "data/what.mp4"

```

\*(On Windows, you can also provide the full path if needed, e.g., `python client.py "C:\\path\\to\\inference\_client\\data\\what.mp4"`)\*



\#### Expected Output:



The client will connect to the server, send the video, and print the result.



```

Sending video 'data/what.mp4' for prediction...



========================================

&nbsp;          INFERENCE RESULT

========================================

&nbsp; Predicted Sign:    WHAT

&nbsp; Confidence:        100.00%

========================================

```



\## Important: Server Configuration



Please note that the gRPC server's IP address and port are \*\*hardcoded\*\* in the `client.py` file.



```python

\# client.py - line 6

with grpc.insecure\_channel('31.97.111.10:50051') as channel:

```



If your server is running on a different IP address or port, you \*\*must\*\* update this line before running the client.



\## Project Structure



\*   `client.py`: The main script to run the gRPC client.

\*   `inference.proto`: The protocol buffer file that defines the gRPC service and message types.

\*   `inference\_pb2.py`: Auto-generated Python code containing the message classes.

\*   `inference\_pb2\_grpc.py`: Auto-generated Python code containing the client and server stubs.

\*   `data/`: A directory containing sample `.mp4` video files for testing.

