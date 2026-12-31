import React from "react";
export default function Login(){
    return(
        <React.Fragment>
           <div className="container mt-5">
                    <div className="row justify-content-center">
                        <div className="col-md-5">
                                <div className="card mt-5">
                                    <div className="card-header bg-success text-white text-center">
                                       <p className="h2">Login Here</p>
                                    </div>
                                    <div className="card-body">
                                        <form action="">
                                            <div className="mb-3">
                                                <label htmlFor="" className="form-label">User Name</label>
                                                <input type="text" placeholder="User Name" className="form-control" />
                                            </div>
                                             <div className="mb-3">
                                                <label htmlFor="" className="form-label">Password</label>
                                                <input type="password" placeholder="Password" className="form-control" />
                                            </div>
                                            <div className="mb-3">
                                                    <button className="btn btn-md btn-outline-success w-100">Login</button>
                                            </div>
                                        </form>
                                    </div>
                                </div>
                        </div>
                    </div>
           </div>
        </React.Fragment>
    )
}