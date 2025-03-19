import * as React from 'react';
import Box from '@mui/material/Box';
import Typography from '@mui/material/Typography';
import { createTheme } from '@mui/material/styles';
import DashboardIcon from '@mui/icons-material/Dashboard';
import ShoppingCartIcon from '@mui/icons-material/ShoppingCart';
import BarChartIcon from '@mui/icons-material/BarChart';
import {
  AppProvider,
  type Router,
  type Navigation,
} from '@toolpad/core/AppProvider';
import { DashboardLayout } from '@toolpad/core/DashboardLayout';
import Categories from './Categories'; 
import ElectronicGadgets from './ElectronicGadgets'; 
import HomeAppliances from './HomeAppliances'; 
import ElectronicAccessories from './ElectronicAccessories'; 
import Orders from './orders'; // Ensure correct import

// Define navigation
const NAVIGATION = [
  {
    segment: 'dashboard',
    title: 'Dashboard',
    icon: <DashboardIcon />,
    onClick: (navigate) => navigate('/dashboard'),
  },
  {
    segment: 'orders',
    title: 'Orders',
    icon: <ShoppingCartIcon />,
    onClick: (navigate) => navigate('/orders'),
  },
  {
    segment: 'reports',
    title: 'Reports',
    icon: <BarChartIcon />,
    onClick: (navigate) => navigate('/reports'),
  },
];

// Define theme
const demoTheme = createTheme({
  cssVariables: {
    colorSchemeSelector: 'data-toolpad-color-scheme',
  },
  colorSchemes: { light: true, dark: true },
  breakpoints: {
    values: {
      xs: 0,
      sm: 600,
      md: 600,
      lg: 1200,
      xl: 1536,
    },
  },
});

// Main page content based on pathname
function DemoPageContent({ pathname }: { pathname: string }) {
  switch (pathname) {
    case '/orders':
      return <Orders />; // Render Orders component for /orders path
    case '/dashboard':
      return (
        <Box
          sx={{
            py: 4,
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            textAlign: 'center',
          }}
        >
          {/* Dashboard content */}
          <Typography>Dashboard content for {pathname}</Typography>
        </Box>
      );
    // Handle other routes like reports, etc.
    default:
      return null;
  }
}

// Main component
interface DemoProps {
  window?: () => Window;
}

export default function DashboardLayoutSidebarCollapsed(props: DemoProps) {
  const { window } = props;

  const [pathname, setPathname] = React.useState('/dashboard'); // Default path

  const router = React.useMemo<Router>(() => {
    return {
      pathname,
      searchParams: new URLSearchParams(),
      navigate: (path) => setPathname(String(path)), // Update pathname on navigation
    };
  }, [pathname]);

  const demoWindow = window !== undefined ? window() : undefined;

  return (
    <AppProvider
      navigation={NAVIGATION}
      router={router}
      theme={demoTheme}
      window={demoWindow}
    >
      {/* Render the DashboardLayout (sidebar) for all pages */}
      <DashboardLayout defaultSidebarCollapsed>
        {/* Render page content based on pathname */}
        <DemoPageContent pathname={pathname} />

        {/* Sections like Categories, Gadgets, etc., that will be displayed in the main content area */}
        {pathname !== '/orders' && (
          <>
            <Typography variant="h3" sx={{ ml: 2 }} gutterBottom>
              Our Categories
            </Typography>
            <Categories /> {/* Render Categories component */}

            <Typography variant="h3" sx={{ ml: 2, mt: 4 }} gutterBottom>
              Electronic Gadgets
            </Typography>
            <ElectronicGadgets /> {/* Render Electronic Gadgets component */}

            <Typography variant="h3" sx={{ ml: 2, mt: 4 }} gutterBottom>
              Home Appliances
            </Typography>
            <HomeAppliances /> {/* Render Home Appliances component */}

            <Typography variant="h3" sx={{ ml: 2, mt: 4 }} gutterBottom>
              Electronic Accessories
            </Typography>
            <ElectronicAccessories /> {/* Render Electronic Accessories component */}
          </>
        )}
      </DashboardLayout>
    </AppProvider>
  );
}
