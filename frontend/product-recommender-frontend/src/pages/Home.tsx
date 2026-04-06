import '../App.css'
import Background from '../Background'
import { Link } from 'react-router-dom';


function Home() {
	
  return (

      
<div className="min-h-screen relative flex justify-center ">
  
	{/* Background */}

	{/* Content */}
	<div className="relative z-10 mt-30 bg-white rounded py-5 px-10 h-fit">
		<h3 className='text-3xl text-cyan-900 font-extrabold mt-2 mb-10' text-center>Choose Model</h3>
		<Link to="/cf" className='btn bg-sky-500 text-white block mx-auto w-fit'>Item-Item CF Model</Link>
	</div>

</div>

  )
}

export default Home
