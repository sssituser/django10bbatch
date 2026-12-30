import React from "react";
import Card1 from '../assets/images/img1.jpg'
import Card2 from '../assets/images/img2.jpg'
import Card3 from '../assets/images/img3.jpg'
import Card4 from '../assets/images/img4.jpg'
export default function Projects(){
    return(
        <React.Fragment>
            <div className="container">
                <div className="row mt-3">
                    <div className="col-md-3">
                        <div className="card">
                            <img src={Card1} style={{width:255,height:200}} className="img-fluid" alt="" />
                            <div className="card-body">
                                <p className="lead">
                                    Lorem ipsum, dolor sit amet consectetur adipisicing elit. Officiis, ducimus non molestias nam eligendi quas!
                                </p>
                                <button className="btn btn-md btn-outline-amber">Read More</button>

                            </div>
                        </div>
                    </div>
                    <div className="col-md-3">
                        <div className="card">
                            <img src={Card2} style={{width:255,height:200}} className="img-fluid" alt="" />
                            <div className="card-body">
                                <p className="lead">
                                    Lorem ipsum, dolor sit amet consectetur adipisicing elit. Officiis, ducimus non molestias nam eligendi quas!
                                </p>
                                <button className="btn btn-md btn-outline-amber">Read More</button>

                            </div>
                        </div>
                    </div>
                    <div className="col-md-3">
                        <div className="card">
                            <img src={Card3} style={{width:255,height:200}} className="img-fluid" alt="" />
                            <div className="card-body">
                                <p className="lead">
                                    Lorem ipsum, dolor sit amet consectetur adipisicing elit. Officiis, ducimus non molestias nam eligendi quas!
                                </p>
                                <button className="btn btn-md btn-outline-amber">Read More</button>

                            </div>
                        </div>
                    </div>
                    <div className="col-md-3">
                        <div className="card">
                            <img src={Card4} style={{width:255,height:200}} className="img-fluid" alt="" />
                            <div className="card-body">
                                <p className="lead">
                                    Lorem ipsum, dolor sit amet consectetur adipisicing elit. Officiis, ducimus non molestias nam eligendi quas!
                                </p>
                                <button className="btn btn-md btn-outline-amber">Read More</button>

                            </div>
                        </div>
                    </div>
                </div>
                <div className="row mt-3">
                    <div className="col-md-3">
                        <div className="card">
                            <img src={Card1} style={{width:255,height:200}} className="img-fluid" alt="" />
                            <div className="card-body">
                                <p className="lead">
                                    Lorem ipsum, dolor sit amet consectetur adipisicing elit. Officiis, ducimus non molestias nam eligendi quas!
                                </p>
                                <button className="btn btn-md btn-outline-amber">Read More</button>

                            </div>
                        </div>
                    </div>
                    <div className="col-md-3">
                        <div className="card">
                            <img src={Card2} style={{width:255,height:200}} className="img-fluid" alt="" />
                            <div className="card-body">
                                <p className="lead">
                                    Lorem ipsum, dolor sit amet consectetur adipisicing elit. Officiis, ducimus non molestias nam eligendi quas!
                                </p>
                                <button className="btn btn-md btn-outline-amber">Read More</button>

                            </div>
                        </div>
                    </div>
                    <div className="col-md-3">
                        <div className="card">
                            <img src={Card3} style={{width:255,height:200}} className="img-fluid" alt="" />
                            <div className="card-body">
                                <p className="lead">
                                    Lorem ipsum, dolor sit amet consectetur adipisicing elit. Officiis, ducimus non molestias nam eligendi quas!
                                </p>
                                <button className="btn btn-md btn-outline-amber">Read More</button>

                            </div>
                        </div>
                    </div>
                    <div className="col-md-3">
                        <div className="card">
                            <img src={Card4} style={{width:255,height:200}} className="img-fluid" alt="" />
                            <div className="card-body">
                                <p className="lead">
                                    Lorem ipsum, dolor sit amet consectetur adipisicing elit. Officiis, ducimus non molestias nam eligendi quas!
                                </p>
                                <button className="btn btn-md btn-outline-amber">Read More</button>

                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </React.Fragment>
    )
}