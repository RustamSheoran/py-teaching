# Common Mistakes

1. **Infinite Loops**
   Forgetting to update the variable inside a `while` loop means the condition is never False. The loop runs forever!
2. **Off-by-one errors with `range()`**
   `range(5)` gives `0, 1, 2, 3, 4`. It stops *before* the number 5. 
   If you want 1 to 5, you must do `range(1, 6)`.
