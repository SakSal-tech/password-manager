# MyPass — Password Generator & Manager
Overview

MyPass is a desktop password manager built with Python that allows users to generate strong, random passwords and store login credentials locally in a structured and searchable format.

The application provides a simple graphical interface and focuses on secure password creation, usability, and safe handling of stored data.

## Technologies Used

Python

Tkinter — desktop GUI

JSON — structured local data storage

Random module — secure psassword generation

Pyperclip — clipboard integration

Exception handling — safer file operations
## Features

Generate strong random passwords using letters, numbers, and symbols

Copy generated passwords directly to clipboard

Store credentials locally using JSON

Search and retrieve saved credentials by website

Desktop GUI built with Tkinter

Error handling for missing or invalid data files



## Project Structure

main.py — application entry point and GUI logic

PasswordGenerator.py — password generation logic

Users.json — local credential storage

logo.png — application branding

.gitignore — excludes sensitive and IDE-specific files

## Security Notes

This project stores credentials locally for learning purposes only.
Sensitive files and plaintext backups are excluded via .gitignore.

