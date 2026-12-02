
using System.Drawing;
using System.Windows.Forms;

namespace QuanLucTraSua
{
    public static class Theme
    {
        // Mau sac chu dao
        public static Color Pink =
            Color.FromArgb(230, 155, 180);

        public static Color LightPink =
            Color.FromArgb(255, 235, 242);

        public static Color Brown =
            Color.FromArgb(120, 75, 55);

        public static Color Cream =
            Color.FromArgb(255, 250, 245);

        public static Color White = Color.White;

        // Dinh dang Form
        public static void StyleForm(Form form)
        {
            form.BackColor = Cream;
            form.Font = new Font(
                "Segoe UI", 10, FontStyle.Regular
            );
            form.StartPosition =
                FormStartPosition.CenterScreen;
        }

        // Dinh dang Button
        public static void StyleButton(Button btn)
        {
            btn.BackColor = Pink;
            btn.ForeColor = White;
            btn.FlatStyle = FlatStyle.Flat;
            btn.FlatAppearance.BorderSize = 0;
            btn.Font = new Font(
                "Segoe UI", 10, FontStyle.Bold
            );
            btn.Cursor = Cursors.Hand;
        }

        // Dinh dang TextBox
        public static void StyleTextBox(TextBox txt)
        {
            txt.BackColor = White;
            txt.ForeColor = Brown;
            txt.Font = new Font(
                "Segoe UI", 10, FontStyle.Regular
            );
        }

        // Dinh dang DataGridView
        public static void StyleGrid(DataGridView grid)
        {
            grid.BackgroundColor = White;
            grid.BorderStyle = BorderStyle.None;
            grid.EnableHeadersVisualStyles = false;

            grid.ColumnHeadersDefaultCellStyle.BackColor = Pink;
            grid.ColumnHeadersDefaultCellStyle.ForeColor = White;
            grid.ColumnHeadersDefaultCellStyle.Font =
                new Font("Segoe UI", 10, FontStyle.Bold);

            grid.DefaultCellStyle.BackColor = White;
            grid.DefaultCellStyle.ForeColor = Brown;
            grid.DefaultCellStyle.SelectionBackColor = LightPink;
            grid.DefaultCellStyle.SelectionForeColor = Brown;

            grid.RowTemplate.Height = 35;
            grid.AutoSizeColumnsMode =
                DataGridViewAutoSizeColumnsMode.Fill;
        }
    }
}
