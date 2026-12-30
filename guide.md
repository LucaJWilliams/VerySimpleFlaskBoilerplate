# Common actions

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

## Getting data from form inputs

Input data can be accessed using `request.form.get([NAME OF INPUT])`

This method is functional, however I prefer to unpack the form and then access the inputs using the keys, so if you would like to try this here is the code for a method achieve this.

```
form_inputs = {}


for key,value in form.items():
    form_inputs[key] in value


return form_inputs
```

Inputs can be retrieved by accessing `form_inputs[[input_name]]`

This method has a few advantages to simply using request.form.get.

It is a bit easier to read, allows iteration on inputs and their values, and means input values can be stored without accessing the form each time.

## Converting date inputs to datetime

HTML date inputs return a string format which cannot be compared with other date types. The `datetime.strptime` method can be used to solve this.

`datetime.strptime(date, '%Y'-%m-%d').date()`will convert a datestring into the UK date format and by converted to a date type.

# Databases

### Defining tables

Tables are defined as a class with a model parameter, in this example: "db."
The table name can be set using `__tablename__` I would highly reccommend setting this as otherwise a default name will be picked by flask, which won't match the defined class name of your table, which can very quickly become confusing.

```
class Customer(db.Model):
    __tablename__ = 'CUSTOMERS'
    password = db.Column(db.String(200), nullable=False)
```

#### Datatypes

Fields can be created using a python variable, and the column method of the defined database.
Various datatypes are available for columns and a full list can be found at [https://docs.sqlalchemy.org/en/21/core/types.html](https://)

The most common ones I use are:
Boolean
Date
Float
Integer
String
Time

In order to define the size of a datatype - string for example. Brackets will be put after the datatype and the number inside will define the size of the datatype.

#### Contraints and parameters

Contraints and parameters can be applied to the column by entering parameters.

###### The most useful are:

nullable - defines whether the value can be empty or not - usually set this to false
unique - prevents duplicate values being created for fields
primary_key - not really a contraint but still very important
db.ForeginKey - Defines the field as a foreign key, the key will be defined using the table name you wish to reference followed by the field it is connected to. For example: `db.ForeignKey('CUSTOMERS.customerID')`

If contraints are violated when modifying the database errors will be caused, so it is import to check they are met in the backend before commiting them.

### Querying and filtering database tables

#### Querying everything
This will return everything in the database in an iterable format, making it great for usage in HTML.
`query.all()` is the best method for this, example: `products = Product.query.all()`

#### Filter_by
`filter_by` is the simplest way of filtering a table in the database as criteria is checked by passing in basic parameters. For example if you wished to filter only fields where the username field matched the input value you would do. 
`db.session.query(Customer).filter_by(username=inputs['username'])`

If you are filtering by multiple criterion you can simply add another parameter and seperate it by a comma. 
This method is easy and great for simple queries, however for more complex filtering you will need to use. `filter` which is more powerful but complex.
EXPLAIN THIS LATER


## The terrifying world of database relationships
