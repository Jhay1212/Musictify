import Navbar from "../components/Navbar"
import ManWithHeadphones from '../assets/man-headphone-bg.jpg';
const Home = () => {
    return (
        <div className="w-screen h-screen">
            <header className=" top-0 z-50">
                <Navbar />
            </header>

            <main className="w-full h-full flex flex-col justify-center items-center">
                <div className="overlay relative">
                    {/* Circle as background layer (behind) */}
                    <div className="absolute bottom-0 left-1/2 -translate-x-1/2 bg-purple-500/30 h-1/2 w-1/2 rounded-full blur-xl -z-10"></div>

                    {/* Image on top layer (in front) */}
                    <img src={ManWithHeadphones} alt="" className="relative z-10" />
                </div>
                <h1 className="text-2xl uppercase">Listen to Music Anytime Anywhere in the world</h1>

            </main>
        </div>
    )
}

export default Home