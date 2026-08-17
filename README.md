# HelloChat

A lightweight peer-to-peer instant messaging tool built with Python and CustomTkinter.

## Overview

HelloChat is a simple yet functional LAN chat application that enables direct communication between two peers without requiring a central server. It features automatic port allocation, concurrent message handling, and a clean modern UI.

## Features

- **Peer-to-Peer Architecture** - Direct socket connection between two parties
- **Automatic Port Allocation** - Random port generation (1024-49151) on each startup
- **Concurrent Message Handling** - Separate threads for sending and receiving messages
- **Real-time Connection Status** - Visual feedback for connection and disconnection events
- **Auto-scroll Chat Window** - Automatically scrolls to display newest messages
- **Modern UI** - Built with CustomTkinter, supports system appearance mode

## Requirements

- Python 3.7+
- customtkinter
- tkinter (built-in)

## Installation

```bash
pip install customtkinter
```

## Usage Guide

Starting the Application

Run the script to launch the application. A random port will be automatically assigned and displayed in the interface.

Establishing a Connection

1. Enter the target IP address in the first input field
2. Enter the target port number in the second input field
3. Click the "Connect" button

Sending Messages

1. Type your message in the text input field at the bottom
2. Click the "Send" button or press the Enter key
3. Messages will appear in the chat window with sender labels

Connection Flow

1. Each instance starts a server thread listening on its assigned port
2. When connecting, the client sends an automatic greeting: "你好呀!"
3. Both parties can send and receive messages simultaneously
4. Disconnection is automatically detected and displayed

----

***Sorry, we don't do translation.***