import { Menu, Music } from "lucide-react"
import { useState } from "react"


const Navbar = () => {
    const [isOpen, setIsOpen] = useState<boolean>(false);
  return (
    <header className="fixed top-0 bg-main backdrop-blud-md z-50 border-b-white w-screen    ">
        <nav className="navbar w-screen">
            <div className="navbar-start flex justify-between w-full gap-10 justify-evenly">
                <div className="flex items-center gap-2 ml-4 ">
                    <Music className="w-8 h-8 text-blue-500" />
                    <span className="text-2xl font-bold text-white ml-4">Musicly</span>
                </div>
                <ul className="flex gap-2 [&>li]:cursor-pointer [&>li:hover]:underline">
                    <li className="block  "></li>
                    <li className="block ">Profile</li>
                    <li className="block ">Playlist</li>
                </ul>
            </div>
        </nav>
    </header>
  )
}

export default Navbar