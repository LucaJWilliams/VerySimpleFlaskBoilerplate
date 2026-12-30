### Common actions

## Sending arguments from HTML to the page route

`url_for`can be used to send data from the HTML to the route of the page. This can be done by simpling adding a named argument to the method. Example: `url_for('main.product', product='1')`

The data can be accessed using request.args, with the key of the argument passed in, in this case "product" `request.args['product'].`

## Password hashing

The libary required for password hasing is werkzeug.security with the `generate_password_hash` and `check_password_hash` methods.

`from werkzeug.security import generate_password_hash, check_password_hash`

### Hashing a password

`generate_password_hash(password)`

`check_password_hash(hashed_password, plaintext_password)`- if the two match, true is returned

## Flashing - banner alerts

### Setting up flashing

The flash method must be imported from flask: `from flask import flash`

A section must be added to the HTML so flask has a place to display the messages. I would suggest putting this in the base.html so that flashes function on all pages.

Indentation is a bit messed up in this code snippet so be sure to add it.

This method will display the latest flash message however the code can be adapted to display all current messages.

```

{% with messages = get_flashed_messages() %}
{% if messages %}
<ul class=flashes>
<li>{{ messages[0] }}</li>
<ul>
{% endif %}
{% endwith %}
```

### Displaying a flash message

A message can be displayed using `flash("Message")`
