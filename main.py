from pyscript import when, display
@when("click", "#myButton")
def handle_click(event):
    web.page["temp"] = "poopopoo"