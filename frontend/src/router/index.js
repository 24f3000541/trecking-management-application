import { createRouter, createWebHistory } from 'vue-router'
import LandingPage from '@/pages/LandingPage.vue';
import RegisterPage from '@/pages/RegisterPage.vue';
import UserLayout from '@/layouts/UserLayout.vue';
import UserDashboard from '@/pages/User/Dashboard.vue';
import UserBrowseTreks from '@/pages/User/BrowseTreks.vue';
import UserBookings from '@/pages/User/Bookings.vue';
import UserHistroy from '@/pages/User/Histroy.vue';
import UserProfile from '@/pages/User/Profile.vue';
import UserSettings from '@/pages/User/Settings.vue';
import AdminLayout from '@/layouts/AdminLayout.vue';
import AdminDashboard from "@/pages/Admin/Dashboard.vue"
import AdminTreks from "@/pages/Admin/Treks.vue"
import AdminStaff from "@/pages/Admin/Staff.vue"
import AdminUsers from "@/pages/Admin/Users.vue"
import AdminBookings from "@/pages/Admin/Bookings.vue"
import AdminReports from "@/pages/Admin/Reports.vue"
import Attendence from '@/pages/Staff/Attendence.vue';
import StaffDashboard from '@/pages/Staff/Dashboard.vue'
import Participants from '@/pages/Staff/Participants.vue';
import StaffProfile from '@/pages/Staff/Profile.vue'
import StaffLayout from '@/layouts/StaffLayout.vue';
import TrekDetails from '@/pages/User/TrekDetails.vue'
import ManageTreks from '@/pages/Staff/ManageTreks.vue';
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      component: LandingPage
    },
    {
      path: '/register',
      component: RegisterPage
    },
    {
      path: '/user',
      component: UserLayout,
      children:[
        {
          path:'dashboard',
          component:UserDashboard
        },
        {
          path:'browse',
          component:UserBrowseTreks
        },
        {
          path:'bookings',
          component:UserBookings
        },
        {
          path:"history",
          component:UserHistroy
        },
        {
          path:'profile',
          component:UserProfile
        },
        {
          path: 'treks/:trekId',
          component: TrekDetails
        }
      ]
    },
    {
      path:'/admin',
      component:AdminLayout,
      children:[
        {
          path:'dashboard',
          component:AdminDashboard
        },
        {
          path:'treks',
          component:AdminTreks
        },
        {
          path:'staff',
          component:AdminStaff
        },
        {
          path:'users',
          component:AdminUsers
        },
        {
          path:'bookings',
          component:AdminBookings
        },
        {
          path:'reports',
          component:AdminReports
        }
      ]
    },
    {
      path:'/staff',
      component:StaffLayout,
      children:[
        {
          path:'dashboard',
          component:StaffDashboard
        },
        {
          path:'treks/manage',
          component:ManageTreks
        },
        {
          path:'attendence',
          component:Attendence
        },
        {
          path:'participants',
          component:Participants
        },
        {
          path:'profile',
          component:StaffProfile
        }
      ]
    }
  ],
})

export default router
