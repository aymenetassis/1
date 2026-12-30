# PRODUCER–CONSUMER SIMULATION
## Interactive Concurrency Visualizer · Operating System II

**Institution:** Université Dr Yahia Farès de Médéa  
**Faculty:** Faculty of Sciences  
**Department:** Computer Science  
**Course:** Operating Systems II  
**Academic year:** 2026–2027

**Students**
- TASSIS AYMENE — Matricule: 202432323913
- HAISSAM IBRAHIM — Matricule: 202332330818

## 1. Introduction

The Producer–Consumer problem is a classical example of concurrent programming. Multiple producer workers create data items and place them in a shared buffer, while consumer workers remove those items. Because both worker groups can operate concurrently, the shared data structure must be protected and the workers must coordinate when the buffer is full or empty.

This project provides an interactive visualizer for the bounded-buffer version of the problem. It combines a Flask web interface with a Python threading implementation. The interface displays producer and consumer workers, the FIFO buffer, occupancy, execution status, operation counters, and an activity log.

### Objectives

- Demonstrate concurrent producer and consumer workers sharing a bounded buffer.
- Show the roles of counting semaphores and mutual exclusion.
- Allow users to change worker counts, buffer capacity, and operation delays.
- Provide start, pause, resume, stop, step, and reset controls.
- Offer optional conversational assistance for Operating Systems and simulation questions.

## 2. The Producer–Consumer Problem

A producer generates an item and inserts it into a shared queue. A consumer removes the next available item. The queue is bounded, so its capacity is fixed at a selected value N.

| Condition | Required behavior |
|---|---|
| Buffer is full | A producer waits until a consumer removes an item and releases a free slot. |
| Buffer is empty | A consumer waits until a producer inserts an item. |
| Buffer has space and items | Producers and consumers may proceed, subject to semaphore permits and mutex protection. |
| Capacity change | A requested capacity smaller than current occupancy is rejected. |

The implementation uses a FIFO deque. Producers append items at the rear and consumers remove items from the front, preserving insertion order.

## 3. Theoretical Background

### Concurrency and race conditions

Concurrency allows multiple threads to make progress during overlapping periods. When threads access shared mutable data without coordination, their operations can interleave unpredictably. A race condition may then produce inconsistent state. The buffer update is therefore treated as a critical section.

### Critical section and mutual exclusion

A critical section is a region of code that accesses shared resources and must not be executed by multiple competing workers at the same time. In this project, the mutex semaphore provides exclusive access while a worker updates the shared deque and related counters.

### Deadlock and blocking

Blocking is expected when a producer has no free buffer slot or a consumer has no available item. Workers obtain their availability permit before acquiring the mutex. The operation delay is applied after the protected update, so the mutex is not held during the delay. This reduces unnecessary contention. The project does not implement a general deadlock-detection algorithm.

## 4. Synchronization Mechanisms

Three semaphores coordinate access to the bounded buffer:

| Semaphore | Initial value | Purpose |
|---|---:|---|
| `empty` | N | Counts free buffer slots. A producer acquires one before inserting an item. |
| `full` | 0 | Counts available items. A consumer acquires one before removing an item. |
| `mutex` | 1 | Ensures exclusive access to the shared buffer update. |

### Producer operation

1. Wait until the simulation is running and obtain permission for the operation.
2. Acquire one permit from `empty`; if no slot is free, wait.
3. Acquire `mutex` and enter the critical section.
4. Append a new item to the FIFO buffer and update the produced counter.
5. Release `mutex`, then release one permit to `full`.
6. Wait for the configured producer delay before the next operation.

### Consumer operation

1. Wait until the simulation is running and obtain permission for the operation.
2. Acquire one permit from `full`; if no item is available, wait.
3. Acquire `mutex` and enter the critical section.
4. Remove the oldest item from the FIFO buffer and update the consumed counter.
5. Release `mutex`, then release one permit to `empty`.
6. Wait for the configured consumer delay before the next operation.

The displayed semaphore values are derived from occupancy: `empty = capacity − occupancy`, `full = occupancy`, and the snapshot reports `mutex = 1` as a simplified indicator rather than exposing its live acquisition state.

## 5. Application Architecture

The application is divided into a browser interface, a Flask server, a simulation module, and an assistant module. The browser sends JSON requests to the server. The server validates user input and delegates simulation operations to the threaded simulation object.

### Main modules

| File | Responsibility |
|---|---|
| `app.py` | Flask application, interface route, state/configuration/control/chat routes, and request validation. |
| `simulation.py` | Worker threads, bounded deque, synchronization semaphores, process states, counters, and event history. |
| `assistant.py` | Explicit simulation-command parser, optional Groq-compatible chat integration, and local fallback answers. |
| `templates/index.html` | Application structure, controls, buffer visualization, floating assistant window, and activity log. |
| `static/app.js` | State polling, interface updates, control and chat requests, and browser-local conversation persistence. |
| `static/style.css` | Retained dark visual identity, responsive simulation layout, and floating chat presentation. |

## 6. Implementation Details

The simulation maintains producer and consumer counts, capacity, delays, worker states, item sequence numbers, produced and consumed totals, and a bounded event history. Configuration is validated before being applied. Supported ranges are 1–8 producers, 1–8 consumers, buffer capacity 1–12, and delays from 0.3 to 8.0 seconds.

Each producer and consumer is represented by a Python daemon thread. Worker loops use events and timed semaphore acquisition so they can respond to pause and stop requests. The simulation exposes state snapshots as dictionaries, and the browser polls while the simulation is running.

| Control | Behavior |
|---|---|
| Start / Resume | Sets the run event and allows workers to continue. |
| Pause | Clears the run event while preserving buffer and counters. |
| Stop | Stops worker threads and preserves buffered items. |
| Step | Selects one worker operation and returns the simulation to a paused state after completion. |
| Reset | Stops workers, empties the buffer, and resets counters and sequence numbering. |
| Configure | Validates settings, stops old workers, preserves buffered items where possible, and reinitializes workers. |

## 7. Interface and Simulation

The interface keeps the original dark palette, header identity, producer and consumer cards, central bounded buffer, controls, and statistics. The assistant is removed from the permanent workspace column and appears in a floating chat window opened by a circular button at the bottom-right. Closing the chat does not change the simulation layout.

The browser renders worker status cards and buffer slots from the latest server snapshot. The activity log can be expanded beneath the controls. Chat history is stored in browser local storage so closing and reopening the floating window does not clear the visible conversation on the same browser.

The screenshots embedded in the PDF are supplied simulation-state captures from the original archive. They predate the floating-chat change and are not represented as new captures of the final floating-chat layout.

## 8. AI Assistant

The assistant has two operating paths. When `GROQ_API_KEY` is configured, the server sends the user question, a current simulation snapshot, and recent conversation turns to the Groq OpenAI-compatible chat-completions endpoint. This path provides generative responses and supports follow-up context.

Explicit imperative simulation commands are parsed locally before an AI request. Supported examples include start, pause, stop, reset, step, and changes to buffer capacity, worker counts, and worker speeds. Questions that merely ask how to perform an action are not treated as commands. The server validates configuration values before applying them.

When no key is configured or the online service fails, the assistant uses a small rule-based educational fallback. It covers selected topics such as semaphores, mutexes, race conditions, bounded-buffer behavior, worker waiting, and current buffer state. This fallback is not generative AI and does not provide the breadth of the online service.

The API key is read only by the server from a local `.env` file. The distributed project contains only `.env.example` with blank credentials. The browser does not receive the key. Recent chat messages are persisted in the browser; a limited recent subset is sent with each request to support follow-up questions.

## 9. Testing and Results

The repository includes unit tests for simulation safety and assistant behavior. The following results distinguish executed checks from checks that could not be completed in the available build environment.

| Check | Observed result |
|---|---|
| Simulation unit tests | 5 passed: buffer bounds, semaphore snapshot counts, pause/resume/reset, step operation, and continued production after consumption. |
| Python syntax compilation | Passed for `app.py`, `assistant.py`, and `simulation.py`. |
| JavaScript syntax check | Passed with Node.js syntax validation. |
| HTML structural checks | Passed basic parsing and required floating-chat/activity-log element checks. |
| Floating-chat browser UI smoke test | Passed with mocked API responses: open, close, send, reopen with messages retained; viewport checks at 1280×900, 768×900, and 390×844. |
| Flask route and browser end-to-end tests | Not executed: Flask was not installed in the available environment and package installation was blocked by unavailable network access. |
| Final floating-chat browser screenshot | Not captured for the same environment limitation. |
| PDF integrity and contents | Opened and parsed after generation; internal section destinations were checked. |
| ZIP integrity | Checked with the standard ZIP integrity test after packaging. |

The results are limited to checks actually performed. The application server, Groq network integration, floating chat interaction in a live browser, and responsive behavior are not claimed as end-to-end verified in this environment.

## 10. Security, Portability, and Limitations

- The final archive excludes `.env` and contains a blank `.env.example`; users must supply their own API key for online generative responses.
- The original archive contained a populated `.env` file. Its credential should be revoked or rotated because it was included in a distributed archive.
- The Flask development server binds to `127.0.0.1` and is intended for local educational use, not public deployment.
- Conversation persistence uses browser local storage on the same browser profile; it is not encrypted or synchronized across devices.
- The offline assistant is limited and rule-based. Broad natural-language assistance requires an external AI service.
- Supplied screenshots document the original simulation view and do not show the final floating-chat modification.

## 11. Conclusion

The project demonstrates the bounded-buffer Producer–Consumer problem using real Python threads and semaphore-based synchronization. The `empty`, `full`, and `mutex` semaphores coordinate free slots, available items, and exclusive buffer access. The web interface exposes simulation state and controls, while the floating assistant provides optional generative support when an external API is configured and a limited local fallback when it is not.

The cleaned package retains the project identity and source structure, removes the populated environment file, provides a Windows launcher and setup instructions, and includes this rewritten academic report. The validation section records successful checks and environment-related verification limits rather than claiming unperformed end-to-end tests.

## 12. References

1. [Python threading documentation](https://docs.python.org/3/library/threading.html)
2. [Python collections — deque](https://docs.python.org/3/library/collections.html#collections.deque)
3. [Flask documentation](https://flask.palletsprojects.com/en/stable/)
4. [Groq OpenAI-compatible API documentation](https://console.groq.com/docs/openai)
