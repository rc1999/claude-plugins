# Formal models

A model checker tries every order of steps, including a crash between any two. Use one only where concurrency, retries or a state machine have already caused a real bug. Elsewhere a test is cheaper.

If the pstack `create-formal-verification-skill` is installed, follow it. Otherwise:

1. **Pick the promise** whose break costs most, and say it in one plain sentence: "an undo never writes over a person's save".
2. **Model the code, not the idea.** One indivisible step in the model is one indivisible step in the code: one transaction, one statement. Reading a row again is a new step. Name each action after its function. TLA+ with TLC suits this in any language.
3. **Replay the past.** Put each past bug back as a variant and check that it breaks the property. A model that catches none of them proves nothing.
4. **Run it in CI** with one command, a pinned and checksummed tool, and bounds that keep it near a minute.
5. **Tie it to the code.** Record each function the model covers with a hash of its body. A test fails when one changes, and tells the reader to compare the model and the code before recording the new hash.
6. **State the bounds**, the assumptions and what is left out.

When the current code breaks the property, replay the steps against the real code. If every step can happen, it is a bug: report it, and keep the property as it is. If one cannot, the model is wrong.

Expect to find bugs nobody has reported. Fix each in its own pull request, with a test in the ordinary suite too.
