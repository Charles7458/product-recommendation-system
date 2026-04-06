import { Routes, Route, Link } from "react-router-dom";
import Background from "./Background";
import Home from "./pages/Home";
import CFRecommendations from "./pages/CFRecommendations";
// import GRURecommendations from "./pages/GRURecommendations";

function App() {
  return (
    <div>
      {/* Simple Navbar */}
      {/* <nav style={{ padding: "10px", borderBottom: "1px solid #ccc" }}>
        <Link to="/" style={{ marginRight: "10px" }}>Home</Link>
        <Link to="/cf" style={{ marginRight: "10px" }}>CF Recs</Link>
        <Link to="/gru">GRU Recs</Link>
      </nav> */}
	<Background />
	<h1 className='text-4xl py-10 shadow-xl text-center text-blue-900 font-extrabold relative z-10'>E-Commerce Product Recommender System</h1>


      {/* Routes */}
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/cf" element={<CFRecommendations />} />
        {/* <Route path="/gru" element={<GRURecommendations />} /> */}
      </Routes>
    </div>
  );
}

export default App;