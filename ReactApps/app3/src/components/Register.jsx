import React from "react";
export default function Register(){
    return(
        <React.Fragment>
            <div className="continer mt-5">
                    <div className="row justify-content-center">
                        <div className="col-md-4">
                            <div className="card">
                                <div className="card-header bg-primary text-white text-center">
                                    <p className="h2">Register Here</p>
                                </div>
                                <div className="card-body">
                                    <form action="">
                                        <div className="mb-3">
                                            <label htmlFor="" className="form-label">Full Name</label>
                                            <input type="text" placeholder="Full Name" className="form-control" />
                                        </div>
                                        <div className="mb-3">
                                            <label htmlFor="" className="form-label">Email</label>
                                            <input type="email" placeholder="Email Id" className="form-control" />
                                        </div>
                                         <div className="mb-3">
                                            <label htmlFor="" className="form-label">User Name</label>
                                            <input type="text" placeholder="User Name" className="form-control" />
                                        </div>
                                        <div className="mb-3">
                                            <label htmlFor="" className="form-label">Password</label>
                                            <input type="password" placeholder="Password" className="form-control" />
                                        </div>
                                        <div className="mb-3">
                                            <button className="btn btn-primary btn-md w-100">Register</button>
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