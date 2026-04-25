# Current System
`Stateless bot ❌` - doesn't remember the previous user input in a chat, so it treats every input as a new input and generates entirely new output.

# Now we are upgrading it to
Context-aware + memory-based bot ✅

```
We are NOT storing data in DB yet
We will use:

👉 tracker.events (Rasa session memory)

✔ Simple
✔ Clean
✔ Enough for a small level of project
```