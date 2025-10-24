🗂️ Mini P2P File Sharing App

A lightweight, peer-to-peer file sharing application that allows users to transfer files directly between devices without relying on a central server. Built with Node.js and JavaScript, this app demonstrates the fundamentals of real-time networking, socket communication, and secure file transfer in a mini, easy-to-understand project.

✨ Features

Direct P2P file transfer – Files are sent directly from one user to another.

Fast and lightweight – Minimal dependencies and optimized performance.

Cross-device compatibility – Works on multiple devices on the same network.

Secure transfers – Files are not stored on any server; transferred directly.

Real-time progress – Shows the status of ongoing file transfers.

Interactive UI – Simple interface for selecting files and sending them.

🛠️ Technologies Used

Node.js – Backend server for managing peer connections.

JavaScript – Handles file transfer logic and real-time events.

Socket.IO – Real-time bi-directional communication between peers.

HTML/CSS – Simple and responsive front-end interface.

JSON – Optional for configuration or metadata handling.

🚀 How It Works

Users connect to the local Node.js server.

Each peer can select a file to send.

Using Socket.IO, the file is streamed directly to the recipient.

Real-time progress shows the transfer status until completion.

🏃‍♂️ How to Run Locally

1️⃣ Clone the repository:

git clone https://github.com/YourUsername/MiniP2PShare.git


2️⃣ Navigate into the project folder:

cd MiniP2PShare


3️⃣ Install dependencies:

npm install


4️⃣ Start the server:

npm run start


5️⃣ Open the application in your browser and connect peers using the local network IP.

💡 Learning Outcomes

Implemented peer-to-peer communication using Socket.IO.

Practiced real-time file transfer concepts.

Learned to build interactive front-end interfaces for file operations.

Gained experience with Node.js networking and event-driven programming.

🎯 Future Enhancements

Add encryption for secure file transfers.

Support large file chunking for faster transfers.

Integrate cloud sync or offline storage options.

Add cross-network transfer using WebRTC.