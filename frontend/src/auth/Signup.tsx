import { useState, useEffect } from "react"
import axios from "axios"
import type UserSignup from "../types/UserSignup"


const Signup = () => {
  const [form, setForm] = useState<UserSignup>({
    username: "",
    email: "",
    password: "",
    confirm_password: ""
  })

  const handleChange = <K extends keyof UserSignup>(key: K, value: UserSignup[K]) => {
    setForm(prev => ({
      ...prev,
      [key]: value
    }))
  }

  const handleSubmit = useEffect(() => {
    try {
      const response = async () => {
        const res = await axios.post("")
      }
    } catch {

    }
  })


  return (
    <div className="w-screen h-screen grid grid-cols-2">
      <div className="bg-orange-400 px-5 py-5 text-white">

        <div className="flex w-full h-full justify-center items-center">
          <div className="container rounded-md w-1/4 border-white  flex flex-col bg-neon-blue">
            <h1>Signup</h1>
          </div>
        </div>

      </div>
      <div className="bg-orange-800 px-5 py-5 text-white w-full h-screen">
        <div className="flex flex-col justify-evenly h-full">
          <h1 className="text-center  text-2xl font-bolder text-blue-300"> Want to listen to music anywhere, anyime free</h1>

          <div className="container">
            <h1>Lorem ipsum dolor sit, amet consectetur adipisicing elit. Ex ut in totam commodi debitis nobis labore ipsum nihil rerum. Sit?</h1>
          </div>


          <div className="container">
            <h1>Lorem ipsum dolor sit, amet consectetur adipisicing elit. Ex ut in totam commodi debitis nobis labore ipsum nihil rerum. Sit?</h1>
          </div>
        </div>
      </div>


    </div>
  )
}

export default Signup