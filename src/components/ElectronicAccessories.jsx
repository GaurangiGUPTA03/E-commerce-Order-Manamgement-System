import * as React from 'react';
import Grid from '@mui/material/Grid';
import Paper from '@mui/material/Paper';

export default function SpacingGrid() {
  const [spacing, setSpacing] = React.useState(2);

  const jsx = `
<Grid container spacing={${spacing}}>
`;

  return (
    <Grid sx={{ flexGrow: 1 }} container spacing={spacing} justifyContent="center" alignItems="center">
      <Grid item xs={12}>
        <Grid container spacing={spacing} sx={{ justifyContent: 'center', textAlign: 'center' }}>
          {[0, 1, 2].map((value) => (
            <Grid key={value} item xs={4}> {/* Increase width of grid items */}
              <Paper
                sx={(theme) => ({
                  height: 200, // Increase height of the paper
                  width: '100%', // Ensure the paper takes full width of the grid item
                  backgroundColor: '#fff',
                  transition: 'all 0.3s ease', // Smooth transition effect
                  '&:hover': {
                    boxShadow: '0px 4px 20px rgba(0, 0, 0, 0.2)', // Shadow on hover
                    transform: 'scale(1.05)', // Slight scaling on hover for added effect
                  },
                  ...theme.applyStyles('dark', {
                    backgroundColor: '#1A2027',
                  }),
                })}
              />
            </Grid>
          ))}
        </Grid>
      </Grid>
    {/* New row of grids */}
    <Grid item xs={12}>
        <Grid container spacing={spacing} sx={{ justifyContent: 'center', textAlign: 'center' }}>
          {[0, 1, 2].map((value) => (
            <Grid key={value} item xs={4}> {/* Increase width of grid items */}
              <Paper
                sx={(theme) => ({
                  height: 200, // Increase height of the paper
                  width: '100%', // Ensure the paper takes full width of the grid item
                  backgroundColor: '#fff',
                  transition: 'all 0.3s ease', // Smooth transition effect
                  '&:hover': {
                    boxShadow: '0px 4px 20px rgba(0, 0, 0, 0.2)', // Shadow on hover
                    transform: 'scale(1.05)', // Slight scaling on hover for added effect
                  },
                  ...theme.applyStyles('dark', {
                    backgroundColor: '#1A2027',
                  }),
                })}
              />
            </Grid>
          ))}
        </Grid>
      </Grid>
    </Grid>
  );
}
