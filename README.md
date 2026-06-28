\# Python TCP Port Scanner



A multi-threaded TCP port scanner built in Python for network reconnaissance and service detection. The scanner efficiently scans a specified range of ports on a target host, identifies open ports, detects common services, attempts banner grabbing, and generates scan reports.



\---



\## Features



\* Multi-threaded TCP port scanning using `ThreadPoolExecutor`

\* Scans custom port ranges

\* Detects open TCP ports

\* Identifies common services using a built-in service map

\* Attempts banner grabbing for additional service information

\* Real-time scanning progress bar

\* Saves scan results to a report file

\* Hostname resolution support

\* Configurable timeout and thread count

\* Summary report with scan duration and discovered ports



\---



\## Technologies Used



\* Python 3

\* Socket Programming

\* ThreadPoolExecutor

\* argparse

\* threading

\* datetime



\---



\## Project Structure



```

python-port-scanner/

│── scanner.py

│── README.md

│── requirements.txt

└── .gitignore

```



\---



\## Installation



Clone the repository:



```bash

git clone https://github.com/harinii1506/python-port-scanner.git

```



Navigate to the project directory:



```bash

cd python-port-scanner

```



No external dependencies are required.



\---



\## Usage



Basic syntax:



```bash

python scanner.py <target> <start\_port> <end\_port>

```



Example:



```bash

python scanner.py scanme.nmap.org 1 1000

```



Using custom thread count:



```bash

python scanner.py scanme.nmap.org 1 1000 -t 200

```



Using custom timeout:



```bash

python scanner.py scanme.nmap.org 1 1000 --timeout 0.5

```



Saving results to a file:



```bash

python scanner.py scanme.nmap.org 1 1000 -o report.txt

```



\---



\## Command Line Arguments



| Argument        | Description                                          |

| --------------- | ---------------------------------------------------- |

| `target`        | Target hostname or IP address                        |

| `start\_port`    | Starting port number                                 |

| `end\_port`      | Ending port number                                   |

| `-t, --threads` | Number of concurrent scanning threads (Default: 100) |

| `--timeout`     | Socket timeout in seconds (Default: 1.0)             |

| `-o, --output`  | Save scan results to a text file                     |



\---



\## Example Output



```

=====================================================

Python TCP Port Scanner

=====================================================

Target   : scanme.nmap.org (45.33.32.156)

Ports    : 1 - 1000

Threads  : 100

Timeout  : 1.0s

Started  : 2026-06-28 17:30:00

=====================================================



\[+] Port 22     OPEN | Service: SSH

\[+] Port 80     OPEN | Service: HTTP



=====================================================

Scan Complete

Duration   : 2.31 seconds

Total Open : 2 port(s)

Open Ports : \[22, 80]

=====================================================

```



\---



\## Future Improvements



\* UDP port scanning

\* Service version detection

\* Operating system fingerprinting

\* CIDR/IP range scanning

\* Export reports in CSV and JSON formats

\* Graphical User Interface (GUI)

\* FastAPI REST API integration



\---



\## Disclaimer



This tool is intended for educational purposes and authorized security assessments only. Always obtain proper permission before scanning networks or systems that you do not own or administer.



\---



\## Author



\*\*Harini\*\*



BE Computer Science and Engineering

Cybersecurity Enthusiast



