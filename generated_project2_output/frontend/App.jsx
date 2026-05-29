```jsx
import React, { useState, useEffect } from 'react';
import { BrowserRouter, Route, Switch } from 'react-router-dom';
import { MuiThemeProvider, createMuiTheme } from '@material-ui/core/styles';
import TodoList from './TodoList';
import TodoForm from './TodoForm';
import Login from './Login';
import Register from './Register';
import axios from 'axios';

const theme = createMuiTheme({
  palette: {
    primary: {
      main: '#333',
    },
    secondary: {
      main: '#666',
    },
  },
});

function App() {
  const [todos, setTodos] = useState([]);
  const [user, setUser] = useState(null);
  const [token, setToken] = useState(localStorage.getItem('token'));

  useEffect(() => {
    if (token) {
      axios.get('/api/todos', {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      })
        .then((response) => {
          setTodos(response.data);
        })
        .catch((error) => {
          console.error(error);
        });
    }
  }, [token]);

  const handleLogin = (username, password) => {
    axios.post('/api/login', {
      username,
      password,
    })
      .then((response) => {
        const token = response.data.token;
        setToken(token);
        localStorage.setItem('token', token);
        axios.get('/api/users/me', {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        })
          .then((response) => {
            setUser(response.data);
          })
          .catch((error) => {
            console.error(error);
          });
      })
      .catch((error) => {
        console.error(error);
      });
  };

  const handleRegister = (username, password, email) => {
    axios.post('/api/register', {
      username,
      password,
      email,
    })
      .then((response) => {
        const token = response.data.token;
        setToken(token);
        localStorage.setItem('token', token);
        axios.get('/api/users/me', {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        })
          .then((response) => {
            setUser(response.data);
          })
          .catch((error) => {
            console.error(error);
          });
      })
      .catch((error) => {
        console.error(error);
      });
  };

  const handleLogout = () => {
    setToken(null);
    localStorage.removeItem('token');
    setUser(null);
  };

  const handleCreateTodo = (title, description, dueDate, priority) => {
    axios.post('/api/todos', {
      title,
      description,
      dueDate,
      priority,
    }, {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    })
      .then((response) => {
        setTodos([...todos, response.data]);
      })
      .catch((error) => {
        console.error(error);
      });
  };

  const handleUpdateTodo = (id, title, description, dueDate, priority) => {
    axios.put(`/api/todos/${id}`, {
      title,
      description,
      dueDate,
      priority,
    }, {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    })
      .then((response) => {
        setTodos(todos.map((todo) => todo._id === id ? response.data : todo));
      })
      .catch((error) => {
        console.error(error);
      });
  };

  const handleDeleteTodo = (id) => {
    axios.delete(`/api/todos/${id}`, {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    })
      .then(() => {
        setTodos(todos.filter((todo) => todo._id !== id));
      })
      .catch((error) => {
        console.error(error);
      });
  };

  return (
    <MuiThemeProvider theme={theme}>
      <BrowserRouter>
        <Switch>
          <Route path="/login" render={(props) => <Login {...props} handleLogin={handleLogin} />} />
          <Route path="/register" render={(props) => <Register {...props} handleRegister={handleRegister} />} />
          <Route path="/todos" render={(props) => <TodoList {...props} todos={todos} handleUpdateTodo={handleUpdateTodo} handleDeleteTodo={handleDeleteTodo} />} />
          <Route path="/create-todo" render={(props) => <TodoForm {...props} handleCreateTodo={handleCreateTodo} />} />
          <Route path="/" render={(props) => <div>Welcome, {user ? user.username : 'Guest'}! <button onClick={handleLogout}>Logout</button></div>} />
        </Switch>
      </BrowserRouter>
    </MuiThemeProvider>
  );
}

export default App;
```