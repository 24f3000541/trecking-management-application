<template>

    <div class="bookings-page">
    
        <div class="page-header">
    
            <div>
                <h1>Manage Bookings</h1>
                <p>Approve, reject and monitor all trek bookings.</p>
            </div>
    
        </div>
    
        <div class="toolbar">
    
            <input
                type="text"
                placeholder="Search Booking..."
            >
    
            <select>
                <option>All Status</option>
                <option>Pending</option>
                <option>Approved</option>
                <option>Rejected</option>
            </select>
    
        </div>
    
        <div class="table-card">
    
            <table>
    
                <thead>
    
                    <tr>
                        <th>Booking ID</th>
                        <th>User</th>
                        <th>Trek</th>
                        <th>Date</th>
                        <th>People</th>
                        <th>Amount</th>
                        <th>Status</th>
                        <th>Actions</th>
                    </tr>
    
                </thead>
    
                <tbody>
    
                    <tr>
    
                        <td>#BK001</td>
    
                        <td>Chetan Varma</td>
    
                        <td>Kedarkantha Trek</td>
    
                        <td>12 Aug 2026</td>
    
                        <td>4</td>
    
                        <td>₹35,996</td>
    
                        <td>
                            <span class="pending">
                                Pending
                            </span>
                        </td>
    
                        <td>
    
                            <button class="view-btn">
                                View
                            </button>
    
                            <button class="approve-btn">
                                Approve
                            </button>
    
                            <button class="reject-btn">
                                Reject
                            </button>
    
                        </td>
    
                    </tr>
    
                    <tr>
    
                        <td>#BK002</td>
    
                        <td>Rahul Sharma</td>
    
                        <td>Hampta Pass</td>
    
                        <td>20 Aug 2026</td>
    
                        <td>2</td>
    
                        <td>₹25,000</td>
    
                        <td>
                            <span class="approved">
                                Approved
                            </span>
                        </td>
    
                        <td>
    
                            <button class="view-btn">
                                View
                            </button>
    
                        </td>
    
                    </tr>
    
                    <tr>
    
                        <td>#BK003</td>
    
                        <td>Priya Singh</td>
    
                        <td>Valley of Flowers</td>
    
                        <td>25 Aug 2026</td>
    
                        <td>3</td>
    
                        <td>₹21,000</td>
    
                        <td>
                            <span class="rejected">
                                Rejected
                            </span>
                        </td>
    
                        <td>
    
                            <button class="view-btn">
                                View
                            </button>
    
                        </td>
    
                    </tr>
    
                </tbody>
    
            </table>
    
        </div>
    
    </div>
    
</template>

<style scoped>
.bookings-page{
    padding:35px;
}

.page-header{
    margin-bottom:30px;
}

.page-header h1{
    font-size:2rem;
    margin-bottom:8px;
}

.page-header p{
    color:#6b7280;
}

.toolbar{
    display:flex;
    gap:20px;
    margin-bottom:25px;
}

.toolbar input,
.toolbar select{
    padding:12px 16px;
    border:1px solid #ddd;
    border-radius:10px;
    outline:none;
}

.toolbar input{
    width:350px;
}

.table-card{
    background:white;
    border-radius:16px;
    padding:20px;
    box-shadow:0 8px 20px rgba(0,0,0,.08);
    overflow-x:auto;
}

table{
    width:100%;
    border-collapse:collapse;
}

th,
td{
    padding:16px;
    text-align:left;
    border-bottom:1px solid #eee;
}

.pending,
.approved,
.rejected{
    color:white;
    padding:6px 14px;
    border-radius:20px;
    font-size:13px;
}

.pending{
    background:#f59e0b;
}

.approved{
    background:#22c55e;
}

.rejected{
    background:#ef4444;
}

.view-btn,
.approve-btn,
.reject-btn{
    border:none;
    color:white;
    padding:8px 14px;
    border-radius:8px;
    cursor:pointer;
    margin-right:8px;
    transition:.3s;
}

.view-btn{
    background:#3b82f6;
}

.view-btn:hover{
    background:#2563eb;
}

.approve-btn{
    background:#22c55e;
}

.approve-btn:hover{
    background:#16a34a;
}

.reject-btn{
    background:#ef4444;
}

.reject-btn:hover{
    background:#dc2626;
}

@media(max-width:768px){

    .toolbar{
        flex-direction:column;
    }

    .toolbar input{
        width:100%;
    }

}
</style>