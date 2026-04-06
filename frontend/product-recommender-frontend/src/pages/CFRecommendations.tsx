
import { useState } from "react";
import Background from "../Background";

function CFRecommendations() {
  const [userId, setUserId] = useState("");
  const [results, setResults] = useState([]);
  const userIds = [ 'A5JLAU2ARJ0BO', 'A1EARN5PUVIF1S',  'ALUNVOQRXOZIA', 'A250AXLRBVYKB4',
  'AT8TIN5JKHO2V', 'A2AEZQ3DGBBLPR', 'A2R6RA8FRBS608', 'A11D1KHM7DVOQK',
  'AYTGG6XTVUG7G', 'A3H78NCT3DJMY2',  'AY8Q1X7G96HV5',  'AUCF61BNJ5ZX7',
 'A2JFOHC9W629IE', 'A11ED8O95W2103', 'A3NCIN6TNL0MGA', 'A2G2QNKDL1Y6AC',
  'ARXU3FESTWMJJ', 'A3FTI86WAVJOLG',   'A6FIAB28IS79', 'A3R9KRIO25CKZV']

  const fetchRecommendations = async () => {
    const res = await fetch(`http://127.0.0.1:8000/recommend/cf/${userId}`);
    const data = await res.json();
    setResults(data.recommendations || []);
    console.log(data.recommendations)
  };

  return (
    <div className="min-h-screen relative flex justify-center">
        <Background/>
        <div className="relative z-10 mt-30 bg-white rounded py-5 px-10 h-fit">
            <h2 className="text-3xl text-cyan-800 font-extrabold mb-10">Item-Item CF Recommendations</h2>
            <div className="flex justify-between">
                <select name="userId" onChange={e=>setUserId(e.target.value)} className="bg-sky-400 rounded ">
                    <option>Select UserId</option>
                    {userIds.map((id,i) =>{
                        return <option value={id}>{id}</option>
                    }
                    )}
                </select>

                <button onClick={fetchRecommendations} className="btn bg-gray-400 hover:bg-black text-white">Get Recommendations</button>
            </div>
            

            <ul className="mt-5 text-center">
                {results.map((item:any, index) => (
                <li key={index}>
                    Item: {item.item_id} | Score: {item.score.toFixed(3)}
                </li>
                ))}
            </ul>
        </div>
      
    </div>
  );
}

export default CFRecommendations;