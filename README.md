M Hamza Naveed - BSCS23174

# StudySync Resilient Distributed System

## Course
Parallel and Distributed Computing (PDC)

## Assignment
Building Resilient Distributed Systems

## Problem Chosen
Fault Tolerance using the Circuit Breaker Pattern.

## Project Description
This project demonstrates how a FastAPI backend can handle failure of an external LLM API. In the naive system, if the LLM API goes down or takes too long to respond, the backend may block and make the whole application slow or unavailable.

To solve this, I implemented a Circuit Breaker pattern. After repeated LLM failures, the circuit opens and the backend stops calling the failing service. Instead, it returns a fallback response quickly so the main application remains available.

## Features
- FastAPI backend
- Custom middleware for student ID header
- Circuit Breaker pattern
- Fallback response when LLM API fails
- Test script to simulate repeated failures
- Every API response includes the required custom header

## Custom Header
Every API response includes:

```text
X-Student-ID: BSCS23174