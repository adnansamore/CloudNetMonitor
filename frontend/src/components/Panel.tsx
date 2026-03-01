import { Paper } from "@mui/material";

export default function Panel({ children }: any) {
  return (
    <Paper
      sx={{
        p: 2,
        backgroundColor: "#020617",
        borderRadius: 2,
        border: "1px solid rgba(148, 163, 184, 0.35)",
        boxShadow: "0 18px 35px rgba(15, 23, 42, 0.9)",
      }}
    >
      {children}
    </Paper>
  );
}