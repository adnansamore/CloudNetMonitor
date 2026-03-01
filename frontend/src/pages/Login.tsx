import {useNavigate} from "react-router-dom";

export default function Login(){

 const nav=useNavigate();

 return(
  <div style={{marginTop:200,textAlign:"center"}}>
   <h2>CloudNetMonitor</h2>
   <button onClick={()=>nav("/dashboard")}>
     Login
   </button>
  </div>
 );
}