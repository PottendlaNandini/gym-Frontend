import React from'react';
export function Card({children,className=''}){return <section className={`card ${className}`}>{children}</section>}
export function CardHead({title,sub,action}){return <div className="card-head"><div><h3>{title}</h3>{sub&&<p>{sub}</p>}</div>{action}</div>}
