// ```jsx
import React from 'react';
import ReactDOM from 'react-dom';
import { BrowserRouter, Route, Switch } from 'react-router-dom';
import { Provider } from 'react-redux';
import { createStore, combineReducers } from 'redux';
import { createMuiTheme, MuiThemeProvider } from '@material-ui/core/styles';

// Import components
import Login from './components/Login';
import Register from './components/Register';
import TodoList from './components/TodoList';
import TodoItem from './components/TodoItem';

// Import reducers
import todoReducer from './reducers/todoReducer';
import authReducer from './reducers/authReducer';

// Create store
const rootReducer = combineReducers({
  todos: todoReducer,
  auth: authReducer
});

const store = createStore(rootReducer);

// Create theme
const theme = createMuiTheme({
  palette: {
    primary: {
      main: '#333'
    }
  }
});

// App component
function App() {
  return (
    <Provider store={store}>
      <MuiThemeProvider theme={theme}>
        <BrowserRouter>
          <Switch>
            <Route path="/login" component={Login} />
            <Route path="/register" component={Register} />
            <Route path="/todos" component={TodoList} />
            <Route path="/todos/:id" component={TodoItem} />
          </Switch>
        </BrowserRouter>
      </MuiThemeProvider>
    </Provider>
  );
}

// Render app
ReactDOM.render(<App />, document.getElementById('root'));
// ```