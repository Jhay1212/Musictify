import { BrowserRouter, Routes, Route,} from 'react-router-dom';
import './App.css';
import Signup from './auth/Signup';
import Login from './auth/Login';
import ForgotPassword from './auth/ForgotPassword';
import Home from './home/Home';

function App() {

  return (
    <BrowserRouter>
      <Routes>
        <Route path='/' element={<Home />}/>
        <Route path='/auth/signup/' element={<Signup />}/>
        <Route path='/auth/login/' element={<Login />}/>
        <Route path='/auth/forgotpassword' element={<ForgotPassword />}/>
        <Route path='/auth/changepassword' element={<ForgotPassword />}/>
      </Routes>
    </BrowserRouter>
  )
}

export default App
