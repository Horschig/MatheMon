# Refactoring Frameworks

## The Mikado Method
Sequential process for structural refactoring:
1. **Goal**: Define target state.
2. **Experiment**: Attempt direct implementation.
3. **Revert**: If compilation or tests fail, roll back (git checkout).
4. **Learning**: Identify the immediate blocker as a new sub-goal.
5. **Iteration**: Satisfy sub-goals until the main goal can be achieved.

## Project SOLID Constraints
- **SRP**: Nodes should either hold Data (Resources) or handle Specific Events (Services). Keep UI in Scenes.
- **Open/Closed**: Use signal listeners (`.connect`) rather than direct node dependencies.
- **Liskov**: Species subclasses must never break `BaseSpecies` contract.

## Code Quality Standards
- **Tab Indents**: GDScript standard.
- **Type Safety**: Use static types (`var x: float`, `func y() -> bool`).
- **Snake Case**: Internal standard.
