---
topic: Formal Verification
logo: logos/shield-check.svg
links:
  - {title: "Formal verification (Wikipedia)", url: "https://en.wikipedia.org/wiki/Formal_verification"}
  - {title: "The seL4 proofs", url: "https://sel4.systems/Verification/proofs.html"}
---
Formal verification uses mathematical proof to show that a program or a design satisfies a precise specification. A test checks the inputs that someone chose; a proof covers every input and state that the specification describes. The main approaches are deductive verification, where the programmer writes contracts and invariants and a solver or proof assistant checks them, and model checking, where a tool explores the reachable states of a model. Known results include an operating system kernel and optimizing compilers, with machine-checked proofs.

In data and backend work, it is most useful where a rare mistake is expensive and hard to reproduce: consensus and replication protocols, transaction handling, parsers of untrusted bytes, cryptography and access rules. Specification languages are used to check the design of distributed systems before the code exists. A proof is only as good as its specification: it says nothing about a requirement that nobody wrote, and it rests on assumptions about the compiler, the operating system and the hardware. Since proofs also take considerable effort, teams usually prove a small critical core and keep integration tests, fault injection and review around it.
