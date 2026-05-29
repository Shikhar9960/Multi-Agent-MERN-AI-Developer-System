// ```javascript
// server.js
const express = require('express');
const mongoose = require('mongoose');
const jwt = require('jsonwebtoken');
const bcrypt = require('bcryptjs');
const cors = require('cors');

const app = express();
app.use(express.json());
app.use(cors());

// Connect to MongoDB
mongoose.connect('mongodb://localhost/todo-app', { useNewUrlParser: true, useUnifiedTopology: true });

// Define user model
const userSchema = new mongoose.Schema({
    username: String,
    password: String,
    email: String
});
const User = mongoose.model('User', userSchema);

// Define todo model
const todoSchema = new mongoose.Schema({
    title: String,
    description: String,
    priority: String,
    dueDate: Date,
    userId: mongoose.Schema.Types.ObjectId
});
const Todo = mongoose.model('Todo', todoSchema);

// Register user
app.post('/users', async (req, res) => {
    try {
        const hashedPassword = await bcrypt.hash(req.body.password, 10);
        const user = new User({
            username: req.body.username,
            password: hashedPassword,
            email: req.body.email
        });
        await user.save();
        res.status(201).send({ message: 'User created successfully' });
    } catch (error) {
        res.status(400).send({ message: 'Error creating user' });
    }
});

// Login user
app.post('/users/login', async (req, res) => {
    try {
        const user = await User.findOne({ username: req.body.username });
        if (!user) {
            return res.status(401).send({ message: 'Invalid username or password' });
        }
        const isValidPassword = await bcrypt.compare(req.body.password, user.password);
        if (!isValidPassword) {
            return res.status(401).send({ message: 'Invalid username or password' });
        }
        const token = jwt.sign({ userId: user._id }, 'secretkey', { expiresIn: '1h' });
        res.send({ token });
    } catch (error) {
        res.status(400).send({ message: 'Error logging in' });
    }
});

// Get all todos for a user
app.get('/todos', authenticate, async (req, res) => {
    try {
        const todos = await Todo.find({ userId: req.user.userId });
        res.send(todos);
    } catch (error) {
        res.status(400).send({ message: 'Error getting todos' });
    }
});

// Create a new todo
app.post('/todos', authenticate, async (req, res) => {
    try {
        const todo = new Todo({
            title: req.body.title,
            description: req.body.description,
            priority: req.body.priority,
            dueDate: req.body.dueDate,
            userId: req.user.userId
        });
        await todo.save();
        res.status(201).send({ message: 'Todo created successfully' });
    } catch (error) {
        res.status(400).send({ message: 'Error creating todo' });
    }
});

// Get a todo by ID
app.get('/todos/:id', authenticate, async (req, res) => {
    try {
        const todo = await Todo.findById(req.params.id);
        if (!todo) {
            return res.status(404).send({ message: 'Todo not found' });
        }
        res.send(todo);
    } catch (error) {
        res.status(400).send({ message: 'Error getting todo' });
    }
});

// Update a todo
app.put('/todos/:id', authenticate, async (req, res) => {
    try {
        const todo = await Todo.findById(req.params.id);
        if (!todo) {
            return res.status(404).send({ message: 'Todo not found' });
        }
        todo.title = req.body.title;
        todo.description = req.body.description;
        todo.priority = req.body.priority;
        todo.dueDate = req.body.dueDate;
        await todo.save();
        res.send({ message: 'Todo updated successfully' });
    } catch (error) {
        res.status(400).send({ message: 'Error updating todo' });
    }
});

// Delete a todo
app.delete('/todos/:id', authenticate, async (req, res) => {
    try {
        await Todo.findByIdAndDelete(req.params.id);
        res.send({ message: 'Todo deleted successfully' });
    } catch (error) {
        res.status(400).send({ message: 'Error deleting todo' });
    }
});

// Authenticate middleware
function authenticate(req, res, next) {
    const token = req.header('Authorization');
    if (!token) {
        return res.status(401).send({ message: 'Access denied. No token provided.' });
    }
    try {
        const decoded = jwt.verify(token, 'secretkey');
        req.user = decoded;
        next();
    } catch (error) {
        res.status(400).send({ message: 'Invalid token' });
    }
}

const port = 3000;
app.listen(port, () => {
    console.log(`Server started on port ${port}`);
});
// ```