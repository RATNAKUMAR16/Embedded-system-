module modulo_counter #(parameter WIDTH = 4, parameter MODULUS = 10) (
  input wire clk, input wire reset, input wire enable, output reg [WIDTH-1:0] count
);
  always @(posedge clk) begin
    if (reset) count <= {WIDTH{1'b0}};
    else if (enable) begin
      if (count >= MODULUS-1) count <= {WIDTH{1'b0}};
      else count <= count + 1'b1;
    end
  end
endmodule
