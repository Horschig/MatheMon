# GDScript Bug Library

## Index Out of Bounds
- **Symptom**: `Index ... is out of size (...)`.
- **Fix**: Check `list.size()` before access. Use `list.get(idx, default)` if applicable.

## Invalid Get/Set (Nil)
- **Symptom**: `Invalid get index 'name' (on base: 'Nil')`.
- **Fix**: Check `if is_instance_valid(u):` or `if u != null:`.
- **Note**: Nodes may be null because they are not yet in the tree or `get_node()` path is wrong.

## Signal Already Connected
- **Symptom**: `SignalAlreadyConnectedError`.
- **Fix**: Use `if not signal_name.is_connected(callback):`.

## Scene Tree State
- **Problem**: Trying to modify node state in `_init()`.
- **Fix**: Move visual/node logic to `_ready()` or use `call_deferred()`.
