import { createRouter, createWebHistory } from 'vue-router'

// 路由配置
const routes = [
  {
    path: '/',
    name: 'Dashboard',
    component: () => import('../views/DashboardView.vue'),
    meta: {
      title: '仪表盘'
    }
  },
  {
    path: '/water-quality',
    name: 'WaterQuality',
    component: () => import('../views/WaterQualityView.vue'),
    meta: {
      title: '水质监测'
    }
  },
  {
    path: '/fish-growth',
    name: 'FishGrowth',
    component: () => import('../views/FishGrowthView.vue'),
    meta: {
      title: '鱼类生长'
    }
  },
  {
    path: '/disease-warning',
    name: 'DiseaseWarning',
    component: () => import('../views/DiseaseWarningView.vue'),
    meta: {
      title: '疾病预警'
    }
  },
  {
    path: '/economic-analysis',
    name: 'EconomicAnalysis',
    component: () => import('../views/EconomicAnalysisView.vue'),
    meta: {
      title: '经济分析'
    }
  },
  {
    path: '/simulation',
    name: 'Simulation',
    component: () => import('../views/SimulationView.vue'),
    meta: {
      title: '数字孪生'
    }
  }
]

// 创建路由实例
const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫，设置页面标题
router.beforeEach((to, from, next) => {
  // 设置页面标题
  document.title = `${to.meta.title || '首页'} - 珠三角地区淡水养殖数字孪生系统`
  next()
})

export default router