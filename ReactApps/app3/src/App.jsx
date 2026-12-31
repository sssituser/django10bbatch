import React from "react";
import Projects from "./components/Projects";
import Register from "./components/Register";
import Login from "./components/Login";


export default function App(){
  return(
    <React.Fragment>
      <Register/>
      <Login/>
    </React.Fragment>
  )

}
