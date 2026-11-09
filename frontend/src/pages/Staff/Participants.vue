<template>

    <div class="participants-page">
    
        <div class="page-header">
    
            <div>
    
                <h1>Participants</h1>
    
                <p>
                    View participant details and mark attendance.
                </p>
    
            </div>
    
        </div>
    
        <div class="toolbar">
    
            <input
                type="text"
                placeholder="Search Participant..."
            >
    
        </div>
    
        <div class="table-card">
    
            <table>
    
                <thead>
    
                    <tr>
    
                        <th>Name</th>
    
                        <th>Age</th>
    
                        <th>Phone</th>
    
                        <th>Emergency Contact</th>
    
                        <th>Medical</th>
    
                        <th>Attendance</th>
    
                    </tr>
    
                </thead>
    
                <tbody>
    
                    <tr>
    
                        <td>Chetan Varma</td>
    
                        <td>21</td>
    
                        <td>9876543210</td>
    
                        <td>9876501234</td>
    
                        <td>None</td>
    
                        <td>
    
                            <button class="present-btn">
                                Present
                            </button>
    
                            <button class="absent-btn">
                                Absent
                            </button>
    
                        </td>
    
                    </tr>
    
                    <tr>
    
                        <td>Rahul Sharma</td>
    
                        <td>24</td>
    
                        <td>9988776655</td>
    
                        <td>9988001122</td>
    
                        <td>Asthma</td>
    
                        <td>
    
                            <button class="present-btn">
                                Present
                            </button>
    
                            <button class="absent-btn">
                                Absent
                            </button>
    
                        </td>
    
                    </tr>
    
                    <tr>
    
                        <td>Priya Singh</td>
    
                        <td>22</td>
    
                        <td>9123456789</td>
    
                        <td>9876505678</td>
    
                        <td>None</td>
    
                        <td>
    
                            <button class="present-btn">
                                Present
                            </button>
    
                            <button class="absent-btn">
                                Absent
                            </button>
    
                        </td>
    
                    </tr>
    
                </tbody>
    
            </table>
    
        </div>
    
    </div>
</template>

<style scoped>
.participants-page{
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
    margin-bottom:25px;
}

.toolbar input{
    width:350px;
    padding:12px 16px;
    border:1px solid #ddd;
    border-radius:10px;
    outline:none;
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

.present-btn,
.absent-btn{
    border:none;
    color:#fff;
    padding:8px 14px;
    border-radius:8px;
    cursor:pointer;
    margin-right:10px;
    transition:.3s;
}

.present-btn{
    background:#22c55e;
}

.present-btn:hover{
    background:#16a34a;
}

.absent-btn{
    background:#ef4444;
}

.absent-btn:hover{
    background:#dc2626;
}

@media(max-width:768px){

    .toolbar input{
        width:100%;
    }

}
</style>
