<template>

    <div class="attendance-page">
    
        <div class="page-header">
    
            <div>
    
                <h1>Attendance Records</h1>
    
                <p>
                    View attendance records for all your assigned treks.
                </p>
    
            </div>
    
        </div>
    
        <div class="toolbar">
    
            <input
                type="text"
                placeholder="Search Trek..."
            >
    
            <select>
    
                <option>All Status</option>
    
                <option>Completed</option>
    
                <option>Pending</option>
    
            </select>
    
        </div>
    
        <div class="table-card">
    
            <table>
    
                <thead>
    
                    <tr>
    
                        <th>Trek</th>
    
                        <th>Date</th>
    
                        <th>Total Participants</th>
    
                        <th>Present</th>
    
                        <th>Absent</th>
    
                        <th>Status</th>
    
                        <th>View</th>
    
                    </tr>
    
                </thead>
    
                <tbody>
    
                    <tr>
    
                        <td>Kedarkantha Trek</td>
    
                        <td>15 Aug 2026</td>
    
                        <td>28</td>
    
                        <td>27</td>
    
                        <td>1</td>
    
                        <td>
    
                            <span class="completed">
                                Completed
                            </span>
    
                        </td>
    
                        <td>
    
                            <button class="view-btn">
                                View Details
                            </button>
    
                        </td>
    
                    </tr>
    
                    <tr>
    
                        <td>Hampta Pass</td>
    
                        <td>20 Aug 2026</td>
    
                        <td>18</td>
    
                        <td>--</td>
    
                        <td>--</td>
    
                        <td>
    
                            <span class="pending">
                                Pending
                            </span>
    
                        </td>
    
                        <td>
    
                            <button class="view-btn">
                                Mark Attendance
                            </button>
    
                        </td>
    
                    </tr>
    
                    <tr>
    
                        <td>Valley of Flowers</td>
    
                        <td>28 Jul 2026</td>
    
                        <td>32</td>
    
                        <td>31</td>
    
                        <td>1</td>
    
                        <td>
    
                            <span class="completed">
                                Completed
                            </span>
    
                        </td>
    
                        <td>
    
                            <button class="view-btn">
                                View Details
                            </button>
    
                        </td>
    
                    </tr>
    
                </tbody>
    
            </table>
    
        </div>
    
    </div>
    
</template>

<style scoped>
.attendance-page{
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
    background:#fff;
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

.completed,
.pending{
    color:white;
    padding:6px 14px;
    border-radius:20px;
    font-size:13px;
}

.completed{
    background:#22c55e;
}

.pending{
    background:#f59e0b;
}

.view-btn{
    border:none;
    background:#3b82f6;
    color:white;
    padding:8px 14px;
    border-radius:8px;
    cursor:pointer;
    transition:.3s;
}

.view-btn:hover{
    background:#2563eb;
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