import {AppBar,Toolbar,Typography} from "@mui/material";

export default function Navbar(){
 return(
  <AppBar position="fixed">
   <Toolbar>
    <Typography>CloudNetMonitor</Typography>
   </Toolbar>
  </AppBar>
 );
}