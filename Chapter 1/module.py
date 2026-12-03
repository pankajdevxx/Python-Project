import importlib

pyjokes = None
if importlib.util.find_spec("pyjokes") is not None:
    pyjokes = importlib.import_module("pyjokes")

# print("Printing Jokes...")

# This prints a random joke
if pyjokes:
    joke = pyjokes.get_joke()
else:
    joke = "pyjokes is not installed. Install it with: pip install pyjokes"
print(joke)


# so thanks
# that was my program
# another line
# Yet another line